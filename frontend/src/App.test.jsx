import React from 'react'
import { renderToStaticMarkup } from 'react-dom/server'
import { describe, expect, it } from 'vitest'
import App from './App'

describe('dashboard shell', () => {
  it('renders the main dashboard heading', () => {
    const markup = renderToStaticMarkup(<App />)

    expect(markup).toContain('Main dashboard')
  })
})
