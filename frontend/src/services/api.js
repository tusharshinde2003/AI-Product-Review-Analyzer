import axios from "axios";

const API_BASE = "https://ai-product-review-analyzer-34ok.onrender.com";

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
    console.error("API CALL FAILED:", error);
    throw error;
  }
};
