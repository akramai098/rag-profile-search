import React, { useState } from "react";
import axios from "axios";

function App() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState([]);

  // ✅ Corrected function: use POST instead of GET
  const handleSearch = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    try {
      const res = await axios.post("http://127.0.0.1:8000/search", {
        query: query,
        k: 5, // number of top results to return
      });
      setResults(res.data);
    } catch (error) {
      console.error("Search error:", error);
      alert("Error fetching search results!");
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>🔍 Profile Search (RAG Demo)</h1>

      {/* Search form */}
      <form onSubmit={handleSearch}>
        <input
          type="text"
          value={query}
          placeholder="Search for a skill, role, or name..."
          onChange={(e) => setQuery(e.target.value)}
          style={{
            padding: "10px",
            width: "300px",
            borderRadius: "8px",
            border: "1px solid gray",
          }}
        />
        <button
          type="submit"
          style={{
            marginLeft: "10px",
            padding: "10px 20px",
            borderRadius: "8px",
            background: "teal",
            color: "white",
            border: "none",
            cursor: "pointer",
          }}
        >
          Search
        </button>
      </form>

      {/* Search results */}
      <div style={{ marginTop: "30px" }}>
        {results.length > 0 ? (
          <ul>
            {results.map((r, i) => (
              <li
                key={i}
                style={{
                  marginBottom: "15px",
                  padding: "10px",
                  border: "1px solid #ddd",
                  borderRadius: "8px",
                }}
              >
                <b>{r.name}</b>
                <br />
                {r.title && <span>{r.title}</span>}
                <br />
                {r.skills && <small>Skills: {r.skills}</small>}
                <br />
                {r.location && <small>Location: {r.location}</small>}
                <br />
                {r.score && (
                  <small style={{ color: "gray" }}>
                    Match score: {r.score.toFixed(3)}
                  </small>
                )}
              </li>
            ))}
          </ul>
        ) : (
          <p>No results yet. Try searching!</p>
        )}
      </div>
    </div>
  );
}

export default App;
