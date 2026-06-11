import { useState } from "react";
import axios from "axios";

function Upload() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [asking, setAsking] = useState(false);

  const [summary, setSummary] = useState("");
  const [summarizing, setSummarizing] = useState(false);

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      setResult(response.data);

      // Reset old data
      setQuestion("");
      setAnswer("");
      setSummary("");

    } catch (error) {
      console.error(error);
      alert("Upload failed");
    } finally {
      setLoading(false);
    }
  };

  const handleAsk = async () => {
    if (!question) {
      alert("Please enter a question");
      return;
    }

    try {
      setAsking(true);

      const response = await axios.get(
        "http://127.0.0.1:8000/ask",
        {
          params: {
            question: question,
          },
        }
      );

      setAnswer(response.data.answer);

    } catch (error) {
      console.error(error);
      alert("Failed to get answer");
    } finally {
      setAsking(false);
    }
  };

  const handleSummary = async () => {
    try {
      setSummarizing(true);

      const response = await axios.get(
        "http://127.0.0.1:8000/summary"
      );

      setSummary(response.data.summary);

    } catch (error) {
      console.error(error);
      alert("Failed to generate summary");
    } finally {
      setSummarizing(false);
    }
  };

  const downloadTranscript = () => {
    const element = document.createElement("a");

    const file = new Blob(
      [result.transcript],
      { type: "text/plain" }
    );

    element.href = URL.createObjectURL(file);
    element.download = "transcript.txt";

    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  const downloadSummary = () => {
    const element = document.createElement("a");

    const file = new Blob(
      [summary],
      { type: "text/plain" }
    );

    element.href = URL.createObjectURL(file);
    element.download = "meeting_summary.txt";

    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  return (
    <div className="bg-white rounded-2xl shadow-md p-6 mt-6">

      {/* Upload Section */}
      <h2 className="text-2xl font-semibold mb-4">
        📤 Upload Meeting
      </h2>

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        className="block w-full border rounded-lg p-3 mb-4"
      />

      <button
        onClick={handleUpload}
        disabled={loading}
        className="bg-blue-600 text-white px-6 py-3 rounded-xl hover:bg-blue-700 disabled:bg-gray-400"
      >
        {loading ? "Uploading..." : "Upload Meeting"}
      </button>

      {result && (
        <div className="mt-6">

          {/* Transcript */}
          <h3 className="text-xl font-bold mb-2">
            📝 Transcript
          </h3>

          <div className="bg-gray-100 p-4 rounded-lg max-h-60 overflow-y-auto whitespace-pre-wrap">
            {result.transcript}
          </div>

          <button
            onClick={downloadTranscript}
            className="mt-4 bg-indigo-600 text-white px-6 py-3 rounded-xl hover:bg-indigo-700"
          >
            ⬇ Download Transcript
          </button>

          {/* Ask Section */}
          <div className="mt-8">

            <h3 className="text-xl font-bold mb-4">
              💬 Ask About Meeting
            </h3>

            <input
              type="text"
              placeholder="Ask anything about this meeting..."
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              className="w-full border rounded-lg p-3 mb-4"
            />

            <button
              onClick={handleAsk}
              disabled={asking}
              className="bg-green-600 text-white px-6 py-3 rounded-xl hover:bg-green-700 disabled:bg-gray-400"
            >
              {asking ? "Thinking..." : "Ask"}
            </button>

            {answer && (
              <div className="bg-gray-100 p-4 rounded-lg mt-4 whitespace-pre-wrap">
                <strong>Answer:</strong>

                <p className="mt-2">
                  {answer}
                </p>
              </div>
            )}

          </div>

          {/* Summary Section */}
          <div className="mt-8">

            <h3 className="text-xl font-bold mb-4">
              📋 Meeting Summary
            </h3>

            <button
              onClick={handleSummary}
              disabled={summarizing}
              className="bg-purple-600 text-white px-6 py-3 rounded-xl hover:bg-purple-700 disabled:bg-gray-400"
            >
              {summarizing ? "Generating..." : "Generate Summary"}
            </button>

            {summary && (
              <>
                <div className="bg-gray-100 p-4 rounded-lg mt-4 whitespace-pre-wrap">
                  {summary}
                </div>

                <button
                  onClick={downloadSummary}
                  className="mt-4 bg-pink-600 text-white px-6 py-3 rounded-xl hover:bg-pink-700"
                >
                  ⬇ Download Summary
                </button>
              </>
            )}

          </div>

        </div>
      )}

    </div>
  );
}

export default Upload;