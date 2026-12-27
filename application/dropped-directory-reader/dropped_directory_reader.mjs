function entryFile(entry) {
  return new Promise((resolve, reject) => entry.file(resolve, reject))
}

async function record(file, path, maximum, records) {
  const bytes = file.size
  records.push({ path, bytes, text: bytes > maximum ? '' : await file.text() })
}

async function readEntry(entry, parent, maximum, ignore, records) {
  const path = parent ? parent + '/' + entry.name : entry.name
  if (ignore(path)) return
  if (entry.isFile) {
    await record(await entryFile(entry), path, maximum, records)
  } else if (entry.isDirectory) {
    const reader = entry.createReader()
    while (true) {
      const batch = await new Promise((resolve, reject) => reader.readEntries(resolve, reject))
      if (!batch.length) break
      for (const child of batch) await readEntry(child, path, maximum, ignore, records)
    }
  }
}

export async function recordsFromDrop(transfer, { maxFileBytes = 40 * 1024 * 1024, ignore = () => false } = {}) {
  const selections = Array.from(transfer.items ?? []).filter(item => item.kind === 'file')
    .map(item => {
      const entry = item.webkitGetAsEntry?.()
      return entry ? { entry } : { file: item.getAsFile?.() }
    })
    .filter(item => item.entry || item.file)
  if (!selections.length) {
    selections.push(...Array.from(transfer.files ?? [], file => ({ file })))
  }
  const records = []
  for (const { entry, file } of selections) {
    if (entry) {
      await readEntry(entry, '', maxFileBytes, ignore, records)
    } else {
      const path = file.webkitRelativePath || file.name
      if (!ignore(path)) await record(file, path, maxFileBytes, records)
    }
  }
  return records
}
