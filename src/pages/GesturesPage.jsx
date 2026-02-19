import { useEffect, useState } from "react";
import { getGestures, addGesture, deleteGesture } from "../api";

export default function GesturesPage() {
  const [gestures, setGestures] = useState([]);
  const [name, setName] = useState("");
  const [action, setAction] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    loadGestures();
  }, []);

  const loadGestures = async () => {
    try {
      const data = await getGestures();
      setGestures(data || []);
    } catch (err) {
      console.error(err);
      setError("Failed to load gestures");
    }
  };

  const handleAdd = async () => {
    if (!name.trim() || !action.trim()) {
      setError("Gesture name and action required");
      return;
    }

    try {
      await addGesture({ name, action });
      setName("");
      setAction("");
      setError("");
      loadGestures();
    } catch (err) {
      console.error(err);
      setError("Failed to add gesture");
    }
  };

  const handleDelete = async (gestureName) => {
    try {
      await deleteGesture({ name: gestureName });
      loadGestures();
    } catch (err) {
      console.error(err);
      setError("Failed to delete gesture");
    }
  };

  return (
    <div className="card">
      <h2>Gesture Manager</h2>

      {error && (
        <p style={{ color: "#ef4444", marginBottom: 10 }}>
          {error}
        </p>
      )}

      {/* Add Gesture Section */}
      <div style={{ marginBottom: 20 }}>
        <input
          placeholder="Gesture name (e.g. fist)"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <input
          placeholder="Action (e.g. volume_up)"
          value={action}
          onChange={(e) => setAction(e.target.value)}
        />

        <button onClick={handleAdd}>Add Gesture</button>
      </div>

      {/* Gesture Table */}
      <table>
        <thead>
          <tr>
            <th>Gesture</th>
            <th>Action</th>
            <th>Delete</th>
          </tr>
        </thead>

        <tbody>
          {gestures.length === 0 && (
            <tr>
              <td colSpan="3">No gestures added yet</td>
            </tr>
          )}

          {gestures.map((g, index) => (
            <tr key={index}>
              <td>{g.name}</td>
              <td>{g.action}</td>
              <td>
                <button
                  className="danger"
                  onClick={() => handleDelete(g.name)}
                >
                  Delete
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
