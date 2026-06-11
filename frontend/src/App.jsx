import Upload from "./components/Upload";

function App() {
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-4xl mx-auto">

        <h1 className="text-4xl font-bold text-center">
          🤖 AI Meeting Assistant
        </h1>

        <Upload />

      </div>
    </div>
  );
}

export default App;