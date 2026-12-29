export async function* capture(page, frames, fps) {
  if (!Number.isSafeInteger(frames) || frames < 0 || !Number.isFinite(fps) || fps <= 0)
    throw new RangeError('Invalid frame count or rate')
  for (let i = 0; i < frames; i++) {
    await page.evaluate(time => window.__seek(time), i / fps)
    await page.evaluate(() => new Promise(done =>
      requestAnimationFrame(() => requestAnimationFrame(() => done()))))
    yield await page.screenshot({ type: 'png' })
  }
}
