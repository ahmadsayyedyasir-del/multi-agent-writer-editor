import { useState } from "react";
import profileImage from "./assets/profile.png";
import "./App.css";

function App() {
  const [topic, setTopic] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const copyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
    alert("Copied to clipboard!");
  };

  const generateContent = async () => {
    if (!topic.trim()) return;

    setLoading(true);
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          topic: topic,
        }),
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error("Error:", error);
      alert("Could not connect to the AI backend.");
    }

    setLoading(false);
  };

  const clearAll = () => {
    setTopic("");
    setResult(null);
  };

  return (
    <div className="app">
      <header className="header">
        <div className="profile">
          <div className="profile-placeholder">
            <img src={profileImage} alt="Sayyed Yasir Ahmad" />
          </div>

          <div>
            <h2>Sayyed Yasir Ahmad</h2>
            <p>AI Engineer | Agentic AI Developer</p>
          </div>
        </div>

        <div className="brand">
          <span>🤖</span>
          Yasir AI Studio
        </div>
      </header>

      <main className="container">
        <section className="hero-section">
          <p className="badge">TWO AI AGENTS • ONE BETTER RESULT</p>

          <h1>
            Multi-Agent
            <span>Writer & Editor</span>
          </h1>

          <p className="subtitle">
            Give your topic to the Writer Agent. The Editor Agent will then
            review, refine, and improve the content.
          </p>
        </section>

        <section className="input-card">
          <label>What would you like to create?</label>

          <textarea
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Example: Write a LinkedIn post about Artificial Intelligence..."
          />

          <div className="button-group">
            <button onClick={generateContent} disabled={loading}>
              {loading ? "Agents are working..." : "Generate Content ✨"}
            </button>

            <button className="clear-button" onClick={clearAll}>
              🗑️ Clear
            </button>
          </div>
        </section>

        {result && (
          <section className="results">
            <div className="result-card writer-card">
              <div className="agent-title">
                <span>✍️</span>

                <div>
                  <h2>Writer Agent</h2>
                  <p>Initial Draft</p>
                </div>
              </div>

              <div className="output">{result.draft}</div>

              <button
                className="copy-button"
                onClick={() => copyToClipboard(result.draft)}
              >
                📋 Copy Draft
              </button>
            </div>

            <div className="arrow">↓</div>

            <div className="result-card editor-card">
              <div className="agent-title">
                <span>🧠</span>

                <div>
                  <h2>Editor Agent</h2>
                  <p>Improved Final Output</p>
                </div>
              </div>

              <div className="output">{result.edited}</div>

              <button
                className="copy-button"
                onClick={() => copyToClipboard(result.edited)}
              >
                📋 Copy Final Output
              </button>
            </div>
          </section>
        )}
      </main>

      <footer>
        Built with ❤️ by <strong>Sayyed Yasir Ahmad</strong>
      </footer>
    </div>
  );
}

export default App;