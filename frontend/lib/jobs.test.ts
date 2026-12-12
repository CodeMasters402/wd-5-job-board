import { describe, expect, it } from "vitest";
import { SEED_JOBS, filterJobs, pipelineCounts } from "./jobs";
describe("job board logic",()=>{
 it("filters by query",()=>{expect(filterJobs(SEED_JOBS,"django","all")).toHaveLength(1);});
 it("filters by type",()=>{expect(filterJobs(SEED_JOBS,"","remote")).toHaveLength(2);});
 it("counts pipeline stages",()=>{expect(pipelineCounts(["applied","interview","interview"])).toMatchObject({applied:1,interview:2,offer:0});});
});
