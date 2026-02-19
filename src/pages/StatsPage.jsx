import { useEffect, useState } from "react";
import { getModels, selectModel } from "../api";

export default function StatsPage() {
  const [models, setModels] = useState([]);

  const loadModels = async () => {
    const data = await getModels();
    setModels(data);
  };

  useEffect(() => {
    loadModels();
  }, []);

  const handleSelect = async (model) => {
    await selectModel(model);
    alert("Model selected!");
  };

  return (
    <div style={{ padding: 30 }}>
      <h2>Models</h2>

      {models.map((m) => (
        <div key={m} style={{ marginBottom: 10 }}>
          {m}
          <button
            style={{ marginLeft: 10 }}
            onClick={() => handleSelect(m)}
          >
            Use
          </button>
        </div>
      ))}
    </div>
  );
}
