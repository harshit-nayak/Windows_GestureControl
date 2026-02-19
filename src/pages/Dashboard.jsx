import { useState } from "react";
import { startEngine, stopEngine } from "../api";

export default function Dashboard() {
  const [engineRunning, setEngineRunning] = useState(false);

  const handleStart = async () => {
    await startEngine();
    setEngineRunning(true);
  };

  const handleStop = async () => {
    await stopEngine();
    setEngineRunning(false);
  };

  return (
    <div>
      <h1>GestureX Dashboard</h1>

      <div className="card">
        <h3>Engine Control</h3>

        {!engineRunning ? (
          <button onClick={handleStart}>Start Engine</button>
        ) : (
          <button className="danger" onClick={handleStop}>
            Stop Engine
          </button>
        )}

        <p>
          Status:{" "}
          <span
            style={{
              color: engineRunning ? "#22c55e" : "#ef4444",
              fontWeight: "bold",
            }}
          >
            {engineRunning ? "Running" : "Stopped"}
          </span>
        </p>
      </div>

      <div className="card">
        <h3>Model Training</h3>
        <button>Train Model</button>
      </div>
    </div>
  );
}
