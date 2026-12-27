export function createParserRunner({ makeWorker, fallback, timeout = 30_000 }) {
  let active

  function cancel() {
    active?.finish({ cancelled: true })
  }

  function run(payload) {
    cancel()
    return new Promise(resolve => {
      let worker, timer
      const job = {
        finish(result) {
          if (active !== job) return
          active = undefined
          clearTimeout(timer)
          worker?.terminate()
          resolve(result)
        },
      }
      active = job

      function parseLocally() {
        if (active !== job) return
        let result
        try {
          result = { document: fallback(payload) }
        } catch (error) {
          result = { error }
        }
        job.finish(result)
      }

      if (!makeWorker) {
        parseLocally()
        return
      }
      try {
        worker = makeWorker()
        worker.addEventListener('message', ({ data }) => {
          job.finish(data?.type === 'result'
            ? { document: data.document }
            : { error: new Error(data?.message ?? 'Parser worker failed') })
        })
        worker.addEventListener('error', parseLocally)
        timer = setTimeout(() => job.finish({ error: new Error('Parser worker timed out') }), timeout)
        worker.postMessage(payload)
      } catch {
        parseLocally()
      }
    })
  }
  return { run, cancel }
}
