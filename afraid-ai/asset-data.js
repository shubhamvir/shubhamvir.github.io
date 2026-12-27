// Information asset inventory, ISO/IEC 27001:2022 A.5.9.
// Fifteen asset groups rather than individual items: the register is the level at which
// ownership, classification and risk are actually decided.
// cls: Restricted | Client confidential | Confidential | Internal
window.ASSETS = [
{i:"A-01",cm:1,n:"Client privileged credentials",t:"Information",z:"Delivery",cls:"Restricted",
own:"Head of Managed Services",cust:"IT",loc:"Credential vault, delivery zone",
ret:"Destroyed at engagement close, within 5 working days",
risks:["R-01","R-03","R-10"],ctl:"A.5.17 \u00b7 A.8.2 \u00b7 A.8.5 \u00b7 A.8.24",
note:"The most sensitive asset the company holds, and the one most consultancies never inventory because the credentials belong to someone else. Every item is checked out against a live engagement and expires with it."},

{i:"A-02",cm:1,n:"Client data held under engagement",t:"Information",z:"Delivery",cls:"Client confidential",
own:"Head of Consulting Delivery",cust:"Engagement lead",loc:"Per-client stores, delivery zone",
ret:"Per the statement of work, default 30 days after close then certified destruction",
risks:["R-02","R-06","R-11","R-15","R-18","R-20","R-25"],ctl:"A.5.33 \u00b7 A.5.34 \u00b7 A.8.3 \u00b7 A.8.10 \u00b7 A.8.24",
note:"Carries the most risk entries of any asset. Retention is contractual rather than chosen, which means the register has to track it per engagement rather than as one company-wide rule."},

{i:"A-03",cm:1,n:"Client application source code",t:"Information",z:"Build",cls:"Client confidential",
own:"Head of Software Engineering",cust:"Engineering leads",loc:"Source repositories, build zone",
ret:"Held for the support term, then transferred to the client and deleted",
risks:["R-04","R-16","R-20"],ctl:"A.8.4 \u00b7 A.5.32 \u00b7 A.8.31",
note:"Client intellectual property. Separated per client so the answer to who at Afraid AI can read a given codebase is a list rather than a shrug."},

{i:"A-04",n:"Engagement register and statements of work",t:"Information",z:"Delivery",cls:"Confidential",
own:"Head of Consulting Delivery",cust:"Delivery operations",loc:"PSA system",
ret:"7 years after close, for contractual and tax purposes",
risks:["R-03","R-19"],ctl:"A.5.15 \u00b7 A.5.18 \u00b7 A.5.20 \u00b7 A.5.31",
note:"Not obviously a security asset, but every access decision in the delivery zone derives from it. If the register is wrong, access control is wrong by construction."},

{i:"A-05",cm:1,n:"Privileged session recordings",t:"Information",z:"Delivery",cls:"Restricted",
own:"Security Operations",cust:"Security Operations",loc:"Write-once store, logging account",
ret:"12 months, or the contractual period where a client requires longer",
risks:["R-13"],ctl:"A.8.15 \u00b7 A.8.16 \u00b7 A.5.28 \u00b7 A.5.33",
note:"Also personal data about staff, so it is access-restricted to Security and disclosed to clients only under the engagement terms. Two interests meet here and the policy has to name both."},

{i:"A-06",n:"Build artifacts and signing keys",t:"Information",z:"Build",cls:"Restricted",
own:"Head of Software Engineering",cust:"Platform engineering",loc:"Artifact registry, hardware-backed key store",
ret:"Artifacts for the support term, keys rotated annually",
risks:["R-05","R-12","R-16"],ctl:"A.8.24 \u00b7 A.8.32 \u00b7 A.5.21",
note:"The signing key is what makes Gate A mean anything. Its compromise would let an attacker produce releases a client would accept as genuine."},

{i:"A-07",n:"Masked test datasets",t:"Information",z:"Build",cls:"Internal",
own:"Head of Software Engineering",cust:"Engineering leads",loc:"Build zone data stores",
ret:"Expires with the engagement that authorised it",
risks:["R-02"],ctl:"A.8.11 \u00b7 A.8.33 \u00b7 A.5.34",
note:"Classified Internal only because masking has been applied and verified. An unmasked set would inherit A-02's classification, which is why Gate B records the masking state rather than assuming it."},

{i:"A-08",n:"Identity directory and authentication data",t:"Information",z:"Corporate",cls:"Restricted",
own:"IT Lead",cust:"IT",loc:"Identity provider",
ret:"Account records 2 years after leaving, authentication logs 12 months",
risks:["R-08","R-10"],ctl:"A.5.16 \u00b7 A.5.17 \u00b7 A.5.18 \u00b7 A.8.5",
note:"The control point the whole architecture depends on. Everything else enforces a decision made here."},

{i:"A-09",n:"Managed endpoint fleet",t:"Hardware",z:"Corporate",cls:"Internal",
own:"IT Lead",cust:"IT",loc:"With staff, mostly off premises",
ret:"4-year refresh, certified wipe or destruction at disposal",
risks:["R-07","R-14","R-24"],ctl:"A.8.1 \u00b7 A.8.7 \u00b7 A.7.9 \u00b7 A.7.14",
note:"210 devices for 200 staff. Almost all of them spend their working life on client sites, home networks and public wifi, so the device is the perimeter."},

{i:"A-10",n:"Email and collaboration content",t:"Information",z:"Corporate",cls:"Confidential",
own:"IT Lead",cust:"IT",loc:"Microsoft 365",
ret:"7 years, with legal hold where applicable",
risks:["R-09","R-14","R-20"],ctl:"A.5.14 \u00b7 A.8.12 \u00b7 A.6.3",
note:"Holds client material in practice however often policy says it should not, which is why data loss prevention sits on outbound rather than relying on instruction."},

{i:"A-11",n:"CRM and professional services automation records",t:"Information",z:"Corporate",cls:"Confidential",
own:"CFO",cust:"Sales operations",loc:"SaaS, EU region",
ret:"7 years after relationship end",
risks:["R-19","R-23"],ctl:"A.5.19 \u00b7 A.5.23 \u00b7 A.8.2",
note:"The commercial shape of every client relationship: pipeline, rates, utilisation and time records. Valuable to a competitor and rarely protected like it."},

{i:"A-12",n:"Finance and payroll systems",t:"Service",z:"Corporate",cls:"Confidential",
own:"CFO",cust:"Finance",loc:"SaaS, EU region",
ret:"7 years, statutory",
risks:["R-09"],ctl:"A.5.3 \u00b7 A.8.2 \u00b7 A.5.14",
note:"Segregation of duties matters more here than technology. No one person can both create a payee and release a payment."},

{i:"A-13",n:"HR and recruitment records",t:"Information",z:"Corporate",cls:"Confidential",
own:"People Lead",cust:"People team",loc:"HRIS, EU region",
ret:"7 years after leaving, candidates 12 months",
risks:["R-10"],ctl:"A.6.1 \u00b7 A.6.2 \u00b7 A.5.34 \u00b7 A.5.33",
note:"Drives joiner mover leaver automation, so its accuracy is an access control dependency and not only a people matter."},

{i:"A-14",n:"ISMS documentation and audit evidence",t:"Information",z:"Corporate",cls:"Internal",
own:"CISO",cust:"Security",loc:"Document repository and the case study repository",
ret:"Full certification cycle, minimum 3 years",
risks:["R-17","R-19","R-22"],ctl:"A.5.1 \u00b7 A.5.36 \u00b7 A.5.37 \u00b7 Clause 7.5",
note:"The asset that proves every other asset is managed. Its loss would not breach a client, but it would cost the certification the client contracts depend on."},

{i:"A-15",n:"Central log store and monitoring data",t:"Information",z:"Corporate",cls:"Restricted",
own:"Security Operations",cust:"Security Operations",loc:"Append-only logging account",
ret:"12 months hot, 24 months cold",
risks:["R-21","R-24"],ctl:"A.8.15 \u00b7 A.8.16 \u00b7 A.8.17 \u00b7 A.5.28",
note:"Nobody outside Security can write to it, including administrators, because a log an administrator can edit is not evidence."}
];

window.ASSETMETA = {
scheme:"Four classification levels. Restricted: compromise would directly harm a client or the company's ability to operate. Client confidential: client material held under contract. Confidential: internal commercial or personal data. Internal: everything else that is not public.",
scope:"Asset groups, not individual items. ISO 27001 asks for an inventory of information and associated assets, and the useful level is the one at which an owner, a classification and a risk can actually be assigned. A register of 210 laptop serial numbers answers no question that A-09 does not answer better.",
review:"Reviewed quarterly by each asset owner and on any significant change, with the engagement register reconciled against live access monthly."
};
