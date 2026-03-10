import { useState } from "react";
import { pmp } from "../api/client.js";
import { Card, Input, Button, Alert, Badge, EmptyState, useForm, useAsync } from "../components/ui.jsx";

function VersionCard({ v }) {
  return (
    <div className="list-card">
      <div className="list-card-header">
        <div>
          <div className="list-card-title">Version {v.version_number}</div>
          <div className="list-card-sub">
            Uploaded {new Date(v.uploaded_at).toLocaleDateString()}
          </div>
        </div>
        <a className="btn btn-ghost" href={v.resume_url} target="_blank" rel="noreferrer">
          View PDF
        </a>
      </div>
    </div>
  );
}

function FeedbackCard({ fb }) {
  return (
    <div className="list-card">
      <div className="list-card-header">
        <div>
          <div className="list-card-title">{fb.reviewer_name}</div>
          <div className="list-card-sub">
            v{fb.version_number} · {fb.reviewer_roll_number}
          </div>
        </div>
        <span className="list-card-date">{new Date(fb.created_at).toLocaleDateString()}</span>
      </div>
      <p className="list-card-notes">{fb.feedback_text}</p>
    </div>
  );
}

export default function ResumeTab() {
  const [activeRole, setActiveRole] = useState("student");
  const [actorRoll, setActorRoll] = useState("");
  const [versions, setVersions] = useState([]);
  const [feedback, setFeedback] = useState([]);
  const [showUpload, setShowUpload] = useState(false);
  const [showFeedback, setShowFeedback] = useState(false);

  const upload = useForm({ roll_number: "", student_name: "", resume_url: "" });
  const feedbackForm = useForm({ submission_id: "", version_id: "", reviewer_roll_number: "", reviewer_name: "", feedback_text: "" });
  const viewForm = useForm({ roll_number: "" });

  const uploadAsync = useAsync();
  const feedbackAsync = useAsync();
  const viewAsync = useAsync();

  const handleUpload = async () => {
    await uploadAsync.run(async () => {
      await pmp.uploadResume(upload.values, activeRole, actorRoll);
      uploadAsync.setSuccess("Resume uploaded successfully!");
      upload.reset();
      setShowUpload(false);
    });
  };

  const handleViewVersions = async () => {
    await viewAsync.run(async () => {
      const data = await pmp.listVersions(viewForm.values.roll_number, activeRole, actorRoll);
      setVersions(data);
    });
  };

  const handleFeedback = async () => {
    await feedbackAsync.run(async () => {
      await pmp.addFeedback(
        { ...feedbackForm.values, submission_id: Number(feedbackForm.values.submission_id), version_id: Number(feedbackForm.values.version_id) },
        activeRole,
        actorRoll
      );
      feedbackAsync.setSuccess("Feedback submitted!");
      feedbackForm.reset();
      setShowFeedback(false);
    });
  };

  const handleViewFeedback = async () => {
    await viewAsync.run(async () => {
      const data = await pmp.feedbackHistory(viewForm.values.roll_number, activeRole, actorRoll);
      setFeedback(data);
    });
  };

  return (
    <div>
      <h1 className="page-title">Resume Verification Portal</h1>
      <p className="page-sub">Upload resumes, request reviews, and track feedback from alumni mentors.</p>

      {/* Role switcher */}
      <Card title="Acting As">
        <p className="card-desc">Resume endpoints use role-based headers (not JWT). Select your role and enter your roll number to proceed.</p>
        <div className="form-grid">
          <div className="field">
            <label className="field-label">Role</label>
            <div className="role-tabs">
              {["student", "reviewer", "admin"].map((r) => (
                <button
                  key={r}
                  className={`role-tab ${activeRole === r ? "role-active" : ""}`}
                  onClick={() => setActiveRole(r)}
                >
                  {r === "student" ? "🎓" : r === "reviewer" ? "🔍" : "⚙️"} {r}
                </button>
              ))}
            </div>
          </div>
          <Input label="Your Roll Number" placeholder="22B1234" value={actorRoll} onChange={(e) => setActorRoll(e.target.value)} />
        </div>
      </Card>

      {/* Upload */}
      {(activeRole === "student" || activeRole === "admin") && (
        <Card title="Upload Resume">
          <Button variant="ghost" onClick={() => setShowUpload((s) => !s)}>
            {showUpload ? "Hide form" : "Upload new resume"}
          </Button>
          {showUpload && (
            <div style={{ marginTop: 12 }}>
              <Alert type="error" message={uploadAsync.error} />
              <Alert type="success" message={uploadAsync.success} />
              <div className="form-grid">
                <Input label="Student Roll Number" placeholder="22B1234" value={upload.values.roll_number} onChange={upload.set("roll_number")} />
                <Input label="Student Name" placeholder="Full name" value={upload.values.student_name} onChange={upload.set("student_name")} />
                <Input label="Resume URL (PDF link)" placeholder="https://..." value={upload.values.resume_url} onChange={upload.set("resume_url")} />
              </div>
              <Button loading={uploadAsync.loading} onClick={handleUpload}>Upload Resume</Button>
            </div>
          )}
        </Card>
      )}

      {/* View versions + feedback history */}
      <Card title="View Resume Versions & Feedback">
        <Alert type="error" message={viewAsync.error} />
        <div className="form-grid">
          <Input label="Student Roll Number" placeholder="22B1234" value={viewForm.values.roll_number} onChange={viewForm.set("roll_number")} />
        </div>
        <div className="btn-row">
          <Button variant="ghost" loading={viewAsync.loading} onClick={handleViewVersions}>Load Versions</Button>
          <Button variant="ghost" loading={viewAsync.loading} onClick={handleViewFeedback}>Load Feedback History</Button>
        </div>

        {versions.length > 0 && (
          <div style={{ marginTop: 12 }}>
            <h3 className="section-sub">Resume Versions</h3>
            {versions.map((v) => <VersionCard key={v.id} v={v} />)}
          </div>
        )}

        {feedback.length > 0 && (
          <div style={{ marginTop: 12 }}>
            <h3 className="section-sub">Feedback History</h3>
            {feedback.map((fb) => <FeedbackCard key={fb.id} fb={fb} />)}
          </div>
        )}
      </Card>

      {/* Add feedback */}
      {(activeRole === "reviewer" || activeRole === "admin") && (
        <Card title="Submit Feedback">
          <Button variant="ghost" onClick={() => setShowFeedback((s) => !s)}>
            {showFeedback ? "Hide form" : "Write feedback"}
          </Button>
          {showFeedback && (
            <div style={{ marginTop: 12 }}>
              <Alert type="error" message={feedbackAsync.error} />
              <Alert type="success" message={feedbackAsync.success} />
              <div className="form-grid">
                <Input label="Submission ID" type="number" value={feedbackForm.values.submission_id} onChange={feedbackForm.set("submission_id")} />
                <Input label="Version ID" type="number" value={feedbackForm.values.version_id} onChange={feedbackForm.set("version_id")} />
                <Input label="Reviewer Roll Number" placeholder="22B9999" value={feedbackForm.values.reviewer_roll_number} onChange={feedbackForm.set("reviewer_roll_number")} />
                <Input label="Reviewer Name" placeholder="Your name" value={feedbackForm.values.reviewer_name} onChange={feedbackForm.set("reviewer_name")} />
              </div>
              <div className="field">
                <label className="field-label">Feedback</label>
                <textarea className="input" rows={4} placeholder="Detailed feedback on the resume…" value={feedbackForm.values.feedback_text} onChange={feedbackForm.set("feedback_text")} />
              </div>
              <Button loading={feedbackAsync.loading} onClick={handleFeedback}>Submit Feedback</Button>
            </div>
          )}
        </Card>
      )}
    </div>
  );
}
