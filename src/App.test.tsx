import { fireEvent, render, screen } from '@testing-library/react'
import { expect, test } from 'vitest'
import App from './App'

test('the button counts clicks', () => {
  render(<App />)
  const button = screen.getByRole('button')
  expect(button).toHaveTextContent('Clicked 0 times')
  fireEvent.click(button)
  expect(button).toHaveTextContent('Clicked 1 time')
})
