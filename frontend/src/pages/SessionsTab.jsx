import { useEffect, useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Input, Button, Alert, Badge, EmptyState, useForm, useAsync } from "../components/ui.jsx";

const STATUS_VARIANTS = { requested: "warning", confirmed: "success", completed: "info", cancelled: "error" };

function SessionCard({ session }) {
  return (
    <div className="list-card">
      <div className="list-card-header">
        <div>
          <div className="list-card-title">{session.session_topic}</div>
          <div className="list-card-sub">with {session.mentor_name}</div>
        </div>
        <Badge label={session.status} variant={STATUS_VARIANTS[session.status] || "default"} />
      </div>
      <div className="list-card-date">
        📅 {new Date(session.session_date).toLocaleDateString(undefined, { dateStyle: "medium" })}
      </div>
    </div>
  );
}

export default function SessionsTab() {
  const [sessions, setSessions] = useState([]);
  const [fetchLoading, setFetchLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);

  const { values, set, reset } = useForm({
    mentor_name: "",
    session_topic: "",
    session_date: "",
    status: "requested",
  });
  const { loading, error, success, setSuccess, run } = useAsync();

  useEffect(() => {
    pmp
      .listSessions()
      .then(setSessions)
      .finally(() => setFetchLoading(false));
  }, []);

  const handleAdd = async () => {
    await run(async () => {
      const item = await pmp.addSession(values);
      setSessions((s) => [item, ...s]);
      setSuccess("Session registered!");
      reset();
      setShowForm(false);
    });
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Mentorship Sessions</h1>
        <Button onClick={() => setShowForm((s) => !s)}>{showForm ? "Cancel" : "+ Add Session"}</Button>
      </div>

      {showForm && (
        <Card title="Register a Session">
          <Alert type="error" message={error} />
          <Alert type="success" message={success} />
          <div className="form-grid">
            <Input label="Mentor Name" placeholder="Dr. Arjun Mehta" value={values.mentor_name} onChange={set("mentor_name")} />
            <Input label="Topic" placeholder="Resume review / Career guidance" value={values.session_topic} onChange={set("session_topic")} />
            <Input label="Date" type="date" value={values.session_date} onChange={set("session_date")} />
            <div className="field">
              <label className="field-label">Status</label>
              <select className="input" value={values.status} onChange={set("status")}>
                <option value="requested">Requested</option>
                <option value="confirmed">Confirmed</option>
                <option value="completed">Completed</option>
                <option value="cancelled">Cancelled</option>
              </select>
            </div>
          </div>
          <Button loading={loading} onClick={handleAdd}>Register Session</Button>
        </Card>
      )}

      {fetchLoading ? (
        <div className="loading-msg">Loading sessions…</div>
      ) : sessions.length === 0 ? (
        <EmptyState icon="📅" message="No sessions yet. Register your first mentorship session." />
      ) : (
        <div className="list-grid">
          {sessions.map((s) => <SessionCard key={s.id} session={s} />)}
        </div>
      )}
    </div>
  );
}
