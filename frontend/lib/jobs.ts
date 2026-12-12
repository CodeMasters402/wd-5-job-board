export type Job = { id:number; title:string; company:string; location:string; job_type:string; salary:string; description:string; skills:string; applications_count:number };
export const SEED_JOBS: Job[] = [
 {id:1,title:"Senior Data Engineer",company:"CodeMasters",location:"Lahore / Remote",job_type:"full-time",salary:"PKR 350k–500k",description:"Build batch and streaming pipelines for client data platforms.",skills:"Python,PostgreSQL,dbt,Prefect",applications_count:1},
 {id:2,title:"Frontend Developer (Next.js)",company:"PixelWorks",location:"Remote",job_type:"remote",salary:"$2,000–3,000/mo",description:"Ship fast, accessible marketing and dashboard UIs.",skills:"Next.js,TypeScript,Tailwind",applications_count:1},
 {id:3,title:"Data Analyst",company:"RetailIQ",location:"Karachi",job_type:"full-time",salary:"PKR 180k–250k",description:"Turn sales data into weekly decisions for store managers.",skills:"SQL,Python,Streamlit",applications_count:1},
 {id:4,title:"Backend Developer (Django)",company:"HealthStack",location:"Islamabad / Hybrid",job_type:"full-time",salary:"PKR 300k–420k",description:"APIs for clinic scheduling and patient records.",skills:"Django REST,PostgreSQL,JWT",applications_count:1},
 {id:5,title:"Product Designer",company:"FinEdge",location:"Remote",job_type:"contract",salary:"$40/hr",description:"Design onboarding flows for a fintech app.",skills:"Figma,Design Systems",applications_count:0},
 {id:6,title:"DevOps Engineer",company:"CloudNine",location:"Remote",job_type:"remote",salary:"$2,500–3,500/mo",description:"CI/CD and observability for a SaaS platform.",skills:"AWS,Terraform,GitHub Actions",applications_count:0},
];
export function filterJobs(jobs:Job[],query:string,type:string):Job[]{
 const q=query.trim().toLowerCase();
 return jobs.filter(j=>(type==="all"||j.job_type===type)&&(!q||`${j.title} ${j.company} ${j.skills} ${j.location}`.toLowerCase().includes(q)));
}
export const PIPELINE=["applied","screening","interview","offer","rejected"] as const;
export function pipelineCounts(statuses:string[]):Record<string,number>{
 const out:Record<string,number>={}; for(const s of PIPELINE) out[s]=0;
 for(const s of statuses) if(s in out) out[s]++; return out;
}
