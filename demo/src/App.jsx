// Store in variable
const greeting = <h1>Hello!</h1>

// Return from function
function getButton(label) {
  return <button>{label}</button>
}

// Use in JSX
function App() {
  return (
    <div>
      {greeting}
      {getButton('Click Me')}
    </div>
  )
}



export default App
