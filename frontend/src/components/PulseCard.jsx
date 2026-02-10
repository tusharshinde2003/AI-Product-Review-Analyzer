import { Doughnut } from "react-chartjs-2";
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(ArcElement, Tooltip, Legend);

export default function PulseCard({ sentiment }) {
  if (!sentiment) return null;

  const positive = sentiment.positive;
  const negative = sentiment.negative;

  const data = {
    labels: ["Positive", "Negative"],
    datasets: [
      {
        data: [positive, negative],
        backgroundColor: ["#22c55e", "#ef4444"],
        borderWidth: 0,
      },
    ],
  };

  const options = {
    cutout: "70%",
    plugins: {
      legend: { display: false },
    },
  };

  return (
    <div className="bg-white rounded-2xl shadow-md p-6 hover:shadow-xl transition">
      <h3 className="font-semibold mb-4">The Pulse</h3>

      <div className="relative w-40 mx-auto">
        <Doughnut data={data} options={options} />
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="text-center">
            <p className="text-2xl font-bold text-green-600">
              {positive}%
            </p>
            <p className="text-sm text-gray-500">Positive</p>
          </div>
        </div>
      </div>

      <div className="mt-4 text-sm space-y-1">
        <p className="flex items-center gap-2">
          <span className="w-3 h-3 bg-green-500 rounded-full" />
          Positive: {positive}%
        </p>
        <p className="flex items-center gap-2">
          <span className="w-3 h-3 bg-red-500 rounded-full" />
          Negative: {negative}%
        </p>
      </div>
    </div>
  );
}
