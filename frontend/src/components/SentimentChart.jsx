import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Doughnut } from "react-chartjs-2";

ChartJS.register(ArcElement, Tooltip, Legend);

export default function SentimentChart({
  positive = 82,
  negative = 18,
}) {
  const data = {
    labels: ["Positive", "Negative"],
    datasets: [
      {
        data: [positive, negative],
        backgroundColor: ["#22c55e", "#ef4444"],
        borderWidth: 0,
        cutout: "70%",
      },
    ],
  };

  const options = {
    responsive: true,
    animation: {
      animateRotate: true,
      duration: 1200,
      easing: "easeOutCubic",
    },
    plugins: {
      legend: {
        display: false,
      },
      tooltip: {
        enabled: true,
      },
    },
  };

  return (
    <div className="relative w-40 h-40 mx-auto">
      <Doughnut data={data} options={options} />
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <div className="text-2xl font-extrabold text-green-500">
          {positive}%
        </div>
        <div className="text-xs text-gray-500">
          Positive
        </div>
      </div>
    </div>
  );
}
