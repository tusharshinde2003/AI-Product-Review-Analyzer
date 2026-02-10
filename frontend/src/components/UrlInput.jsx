import { useState } from "react";

export default function UrlInput({ onAnalyze, loading }) {
  const [url, setUrl] = useState("");

  return (
    <div className="max-w-xl w-full flex items-center rounded-full bg-white shadow-xl border border-gray-200 overflow-hidden">
      <input
        type="text"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        placeholder="Paste Amazon, Flipkart, or eBay product link..."
        className="flex-1 px-6 py-4 text-gray-700 outline-none"
      />
      <button
        onClick={() => onAnalyze(url)}
        disabled={loading}
        className={`px-8 py-4 font-semibold text-white ${
          loading
            ? "bg-indigo-400 cursor-not-allowed"
            : "bg-indigo-600 hover:bg-indigo-700"
        }`}
      >
        {loading ? "Scanning..." : "Scan Now ⚙️"}
      </button>
    </div>
  );
}
