import { useEffect, useState } from "react";
import { getModels, selectModel } from "../api";

export default function ModelsPage() {
  const [models, setModels] = useState([]);

  useEffect(() => {
    loadModels();
  }, []);

  const loadModels = async () => {
    const data = await getModels();
    setModels(data);
  };

  const handleSelect = async (model) => {
    await selectModel(model);
    alert("Model selected");
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Models</h2>

      <ul>
        {models.map((model, index) => (
          <li key={index}>
            {model}
            <button onClick={() => handleSelect(model)}>
              Select
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}
