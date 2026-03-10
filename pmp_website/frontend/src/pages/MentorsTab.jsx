import { useEffect, useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Input, Button, Alert, EmptyState, useForm, useAsync } from "../components/ui.jsx";

function MentorCard({ mentor }) {
  return (
    <div className="list-card">
      <div className="list-card-header">
        <div className="mentor-avatar">{mentor.mentor_name[0]}</div>
        <div>
          <div className="list-card-title">{mentor.mentor_name}</div>
          <div className="list-card-sub">{mentor.mentor_domain}</div>
        </div>
      </div>
      {mentor.notes && <p className="list-card-notes">{mentor.notes}</p>}
      <div className="list-card-date">Saved {new Date(mentor.created_at).toLocaleDateString()}</div>
    </div>
  );
}

export default function MentorsTab() {
  const [mentors, setMentors] = useState([]);
  const [fetchLoading, setFetchLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);

  const { values, set, reset } = useForm({ mentor_name: "", mentor_domain: "", notes: "" });
  const { loading, error, success, setSuccess, run } = useAsync();

  const load = () =>
    pmp
      .listMentors()
      .then(setMentors)
      .finally(() => setFetchLoading(false));

  useEffect(() => { load(); }, []);

  const handleAdd = async () => {
    await run(async () => {
      const item = await pmp.addMentor(values);
      setMentors((m) => [item, ...m]);
      setSuccess("Mentor saved!");
      reset();
      setShowForm(false);
    });
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Saved Mentors</h1>
        <Button onClick={() => setShowForm((s) => !s)}>{showForm ? "Cancel" : "+ Save Mentor"}</Button>
      </div>

      {showForm && (
        <Card title="Save a Mentor">
          <Alert type="error" message={error} />
          <Alert type="success" message={success} />
          <div className="form-grid">
            <Input label="Mentor Name" placeholder="Dr. Arjun Mehta" value={values.mentor_name} onChange={set("mentor_name")} />
            <Input label="Domain / Field" placeholder="e.g. Machine Learning, Finance" value={values.mentor_domain} onChange={set("mentor_domain")} />
          </div>
          <div className="field">
            <label className="field-label">Notes (optional)</label>
            <textarea className="input" rows={2} placeholder="Why you want to connect…" value={values.notes} onChange={set("notes")} />
          </div>
          <Button loading={loading} onClick={handleAdd}>Save</Button>
        </Card>
      )}

      {fetchLoading ? (
        <div className="loading-msg">Loading mentors…</div>
      ) : mentors.length === 0 ? (
        <EmptyState icon="🌟" message="No saved mentors yet. Click '+ Save Mentor' to add one." />
      ) : (
        <div className="list-grid">
          {mentors.map((m) => <MentorCard key={m.id} mentor={m} />)}
        </div>
      )}
    </div>
  );
}
