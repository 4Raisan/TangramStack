import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
const { clsx } = require('clsx')
const { twMerge } = require('tailwind-merge')

export function classes(...values) {
  return twMerge(clsx(...values))
}
