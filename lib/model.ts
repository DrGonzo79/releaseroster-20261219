export type Consent = "commercial" | "ai-training-yes" | "ai-training-no";
export type SignerStatus = "signed" | "pending" | "declined";
export type Signer = {id:string;name:string;email:string;status:SignerStatus;signedAt:string|null;consent:Consent[];linkedAssets:number};
export function completion(signers: Signer[]) {const signed=signers.filter((item)=>item.status==="signed").length;return {signed,total:signers.length,percent:Math.round((signed/signers.length)*100)}}
export function csvFor(signers: Signer[]) {const rows=[["name","email","status","signed_at","ai_consent","linked_assets"],...signers.map((s)=>[s.name,s.email,s.status,s.signedAt??"",s.consent.includes("ai-training-yes")?"yes":s.consent.includes("ai-training-no")?"no":"pending",String(s.linkedAssets)])];return rows.map((row)=>row.map((value)=>`"${value.replaceAll('"','""')}"`).join(",")).join("\n")}
