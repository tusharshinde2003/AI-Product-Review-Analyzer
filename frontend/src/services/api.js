import axios from "axios";

// ⚠️ MUST MATCH BACKEND PORT EXACTLY
const API_BASE = "http://127.0.0.1:8000";

export const analyzeProduct = async (url) => {
  try {
    const response = await axios.post(
      `${API_BASE}/api/analyze`,
      { url },
      {
        headers: {
          "Content-Type": "application/json",
        },
      }
    );

    return response.data;
  } catch (error) {
    console.error("❌ API ERROR:", error);
    throw error;
  }
};
