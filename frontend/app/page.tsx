"use client";
import { useEffect, useMemo, useState } from "react";
import { SEED_JOBS, filterJobs, pipelineCounts, type Job } from "../lib/jobs";
const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
export default function Page(){
 const [jobs,setJobs]=useState<Job[]>(SEED_JOBS);
 const [query,setQuery]=useState(""); const [type,setType]=useState("all");
 const [statuses,setStatuses]=useState<string[]>(["interview","screening","applied","offer"]);
 const [applied,setApplied]=useState<number[]>([]);
 useEffect(()=>{ // Live Django API when running; seed data keeps the demo usable offline.
   fetch(`${API}/api/jobs/`).then(r=>r.ok?r.json():Promise.reject()).then(setJobs).catch(()=>{});
   fetch(`${API}/api/applications/`).then(r=>r.ok?r.json():Promise.reject()).then((a:any[])=>setStatuses(a.map(x=>x.status))).catch(()=>{});
 },[]);
 const shown=useMemo(()=>filterJobs(jobs,query,type),[jobs,query,type]);
 const counts=pipelineCounts(statuses);
 return <main>
  <div style={{color:"#f5b82e",fontWeight:700}}>HIREBOARD · WD-5</div>
  <h1>Job Board with Applicant Tracking</h1>
  <p className="sub">Post a job, apply with a CV, and track every application from inbox to interview. Next.js frontend · Django REST + JWT + Swagger backend.</p>
  <section className="stats">
   <div className="stat"><b>{jobs.length}</b><span>Open jobs</span></div>
   <div className="stat"><b>{statuses.length}</b><span>Applications</span></div>
   <div className="stat"><b>{counts.interview}</b><span>In interview</span></div>
   <div className="stat"><b>{counts.offer}</b><span>Offers</span></div>
  </section>
  <div className="controls">
   <input placeholder="Search title, company, skill…" value={query} onChange={e=>setQuery(e.target.value)} />
   <select value={type} onChange={e=>setType(e.target.value)}>
    <option value="all">All types</option><option value="full-time">Full-time</option><option value="remote">Remote</option><option value="contract">Contract</option><option value="part-time">Part-time</option>
   </select>
  </div>
  <section className="grid">{shown.map(j=><article className="card" key={j.id}>
   <h3>{j.title}</h3><div className="meta">{j.company} · {j.location} · {j.job_type}</div>
   <p>{j.description}</p><div className="salary">{j.salary}</div>
   <div>{j.skills.split(",").map(s=><span className="chip" key={s}>{s.trim()}</span>)}</div>
   <button onClick={()=>setApplied(a=>a.includes(j.id)?a:[...a,j.id])}>{applied.includes(j.id)?"✓ Applied":"Apply with CV"}</button>
   <span className="meta" style={{marginLeft:12}}>{j.applications_count} applicant(s)</span>
  </article>)}</section>
  <h2 style={{marginTop:36}}>Applicant pipeline</h2>
  <div className="pipe">{Object.entries(counts).map(([s,n])=><div className="stage" key={s}>{s} <b>{n}</b></div>)}</div>
 </main>;
}
