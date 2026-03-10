import { useEffect, useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Input, Button, Alert, Badge, EmptyState, useForm, useAsync } from "../components/ui.jsx";

const PRIORITY_LABELS = { 1: "High", 2: "Med-High", 3: "Medium", 4: "Med-Low", 5: "Low" };
const PRIORITY_VARIANTS = { 1: "error", 2: "warning", 3: "info", 4: "default", 5: "default" };

function WishlistCard({ item }) {
  return (
    <div className="list-card">
      <div className="list-card-header">
        <div>
          <div className="list-card-title">{item.company}</div>
          <div className="list-card-sub">{item.role}</div>
        </div>
        <Badge
          label={`Priority: ${PRIORITY_LABELS[item.priority] || item.priority}`}
          variant={PRIORITY_VARIANTS[item.priority] || "default"}
        />
      </div>
    </div>
  );
}

export default function WishlistTab() {
  const [items, setItems] = useState([]);
  const [fetchLoading, setFetchLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);

  const { values, set, reset } = useForm({ company: "", role: "", priority: 3 });
  const { loading, error, success, setSuccess, run } = useAsync();

  useEffect(() => {
    pmp
      .listWishlist()
      .then(setItems)
      .finally(() => setFetchLoading(false));
  }, []);

  const handleAdd = async () => {
    await run(async () => {
      const item = await pmp.addWishlist({ ...values, priority: Number(values.priority) });
      setItems((prev) => [item, ...prev]);
      setSuccess("Added to wishlist!");
      reset();
      setShowForm(false);
    });
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Company Wishlist</h1>
        <Button onClick={() => setShowForm((s) => !s)}>{showForm ? "Cancel" : "+ Add to Wishlist"}</Button>
      </div>

      {showForm && (
        <Card title="Add Company / Role">
          <Alert type="error" message={error} />
          <Alert type="success" message={success} />
          <div className="form-grid">
            <Input label="Company" placeholder="e.g. Google" value={values.company} onChange={set("company")} />
            <Input label="Role" placeholder="e.g. Software Engineer" value={values.role} onChange={set("role")} />
            <div className="field">
              <label className="field-label">Priority (1 = highest)</label>
              <input
                className="input"
                type="range"
                min={1}
                max={5}
                value={values.priority}
                onChange={set("priority")}
                style={{ padding: 0, border: "none" }}
              />
              <div className="range-label">{PRIORITY_LABELS[values.priority]} (Priority {values.priority})</div>
            </div>
          </div>
          <Button loading={loading} onClick={handleAdd}>Add to Wishlist</Button>
        </Card>
      )}

      {fetchLoading ? (
        <div className="loading-msg">Loading wishlist…</div>
      ) : items.length === 0 ? (
        <EmptyState icon="🎯" message="Your wishlist is empty. Add companies and roles you're targeting." />
      ) : (
        <div className="list-grid">
          {[...items].sort((a, b) => a.priority - b.priority).map((i) => (
            <WishlistCard key={i.id} item={i} />
          ))}
        </div>
      )}
    </div>
  );
}
