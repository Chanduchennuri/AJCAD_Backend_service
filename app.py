from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from email_service import send_email, DEVELOPER_EMAIL
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(title="AK CAD Solutions — Email API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://akcadsolutions.page.gd"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "AK CAD Solutions email service running"}


# ──────────────────────────────────────────────
#  REQUEST MODEL
# ──────────────────────────────────────────────

class ProjectRequest(BaseModel):
    name: str
    company: str | None = ""
    email: EmailStr
    service: str
    project: str          # project details / message


# ══════════════════════════════════════════════════════════════════
#  CLIENT CONFIRMATION EMAIL
#  Sent to the person who filled the form
# ══════════════════════════════════════════════════════════════════

def client_email(name: str, email: str, company: str, service: str, project: str) -> str:
    company_row = ""
    if company:
        company_row = f"""
        <!-- Company -->
        <tr>
          <td style="padding:0 40px 12px;">
            <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
                   style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
              <tr>
                <td width="52" style="padding:14px;">
                  <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                              display:flex;align-items:center;justify-content:center;
                              text-align:center;line-height:38px;font-size:17px;">🏭</div>
                </td>
                <td style="padding:14px 14px 14px 0;">
                  <p style="font-family:Arial,sans-serif;font-size:10px;color:#94A3B8;
                            text-transform:uppercase;letter-spacing:0.12em;margin:0 0 3px;">Company / Firm</p>
                  <p style="font-family:Arial,sans-serif;font-size:15px;color:#1E293B;
                            font-weight:600;margin:0;">{company}</p>
                </td>
              </tr>
            </table>
          </td>
        </tr>"""

    ts = datetime.utcnow().strftime("%d %b %Y")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Request Received — AK 3D CAD Solutions</title>
<style>
  body,table,td,p,a{{margin:0;padding:0;}}
  body{{-webkit-text-size-adjust:100%;background:#F1F5F9;font-family:Arial,sans-serif;}}
  table{{border-collapse:collapse;}}
  a{{text-decoration:none;}}
  img{{border:0;display:block;}}
  @media only screen and (max-width:600px){{
    .outer{{padding:16px 0 !important;}}
    .card{{border-radius:0 !important;}}
    .hero-pad{{padding:36px 20px 28px !important;}}
    .body-pad{{padding:0 20px 20px !important;}}
    .step-row td:first-child{{display:none !important;}}
  }}
</style>
</head>
<body style="background:#F1F5F9;margin:0;padding:0;">

<!-- Preheader -->
<div style="display:none;max-height:0;overflow:hidden;font-size:1px;color:#F1F5F9;">
  Hi {name} — your CAD project request has been received. I'll review and respond within 24 hours.
</div>

<table width="100%" cellpadding="0" cellspacing="0" role="presentation"
       style="background:#F1F5F9;padding:40px 16px;" class="outer">
<tr><td align="center">

<table width="600" cellpadding="0" cellspacing="0" role="presentation" class="card"
       style="background:#FFFFFF;border-radius:20px;
              box-shadow:0 4px 24px rgba(0,30,80,0.10),0 1px 4px rgba(0,30,80,0.06);
              overflow:hidden;max-width:100%;">

  <!-- TOP ACCENT BAR -->
  <tr>
    <td style="height:4px;background:linear-gradient(90deg,#0057FF 0%,#00B4D8 50%,#00C16A 100%);"></td>
  </tr>

  <!-- HERO -->
  <tr>
    <td class="hero-pad"
        style="padding:44px 40px 32px;text-align:center;
               background:linear-gradient(160deg,#EEF3FF 0%,#FFFFFF 60%);">
      <!-- Logo mark -->
      <div style="width:64px;height:64px;margin:0 auto 20px;
                  background:linear-gradient(135deg,#0057FF,#00B4D8);
                  border-radius:18px;text-align:center;line-height:64px;font-size:26px;
                  box-shadow:0 8px 28px rgba(0,87,255,0.30);">⚙️</div>

      <p style="font-size:11px;font-weight:700;color:#0057FF;
                letter-spacing:0.18em;text-transform:uppercase;margin:0 0 10px;">
        AK 3D CAD SOLUTIONS
      </p>
      <h1 style="font-size:26px;font-weight:800;color:#0F172A;
                 line-height:1.25;margin:0 0 12px;">
        Request Received! 🎯
      </h1>
      <p style="font-size:15px;color:#64748B;line-height:1.65;
                margin:0 auto;max-width:380px;">
        Hi <strong style="color:#0F172A;">{name}</strong> — your project details are in my queue.
        I personally review every request within <strong style="color:#0057FF;">24 hours</strong>.
      </p>
    </td>
  </tr>

  <!-- DIVIDER -->
  <tr><td style="padding:0 40px;">
    <div style="height:1px;background:linear-gradient(90deg,transparent,#E2E8F0,transparent);"></div>
  </td></tr>

  <!-- SUMMARY LABEL -->
  <tr>
    <td style="padding:24px 40px 14px;">
      <p style="font-size:10px;font-weight:700;color:#0057FF;
                letter-spacing:0.16em;text-transform:uppercase;margin:0;">
        ◆ YOUR REQUEST SUMMARY
      </p>
    </td>
  </tr>

  <!-- Name -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                        text-align:center;line-height:38px;font-size:17px;">👤</div>
          </td>
          <td style="padding:14px 14px 14px 0;">
            <p style="font-size:10px;color:#94A3B8;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;">Your Name</p>
            <p style="font-size:15px;color:#1E293B;font-weight:600;margin:0;">{name}</p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- Email -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                        text-align:center;line-height:38px;font-size:17px;">✉️</div>
          </td>
          <td style="padding:14px 14px 14px 0;">
            <p style="font-size:10px;color:#94A3B8;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;">Email Address</p>
            <p style="font-size:15px;color:#1E293B;font-weight:600;margin:0;">{email}</p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  {company_row}

  <!-- Service — highlighted blue pill -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;background:linear-gradient(135deg,#EEF3FF,#E0F2FF);
                    border:1.5px solid #BFCEFF;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;
                        background:linear-gradient(135deg,#0057FF,#00B4D8);
                        border-radius:10px;text-align:center;line-height:38px;font-size:17px;
                        box-shadow:0 4px 12px rgba(0,87,255,0.30);">🔧</div>
          </td>
          <td style="padding:14px 14px 14px 0;">
            <p style="font-size:10px;color:#0057FF;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;font-weight:700;">Service Requested</p>
            <p style="font-size:15px;color:#0039B3;font-weight:700;margin:0;">{service}</p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- Project details -->
  <tr>
    <td style="padding:0 40px 28px;">
      <p style="font-size:10px;font-weight:700;color:#94A3B8;
                letter-spacing:0.14em;text-transform:uppercase;margin:0 0 10px;">
        YOUR MESSAGE
      </p>
      <div style="background:#F8FAFF;border-radius:12px;border:1px solid #E2E8F0;
                  padding:18px 20px;border-left:3px solid #0057FF;">
        <p style="font-size:14px;color:#475569;line-height:1.75;margin:0;
                  white-space:pre-wrap;">{project}</p>
      </div>
    </td>
  </tr>

  <!-- DIVIDER -->
  <tr><td style="padding:0 40px;">
    <div style="height:1px;background:linear-gradient(90deg,transparent,#E2E8F0,transparent);"></div>
  </td></tr>

  <!-- WHAT HAPPENS NEXT -->
  <tr>
    <td style="padding:24px 40px 8px;">
      <p style="font-size:10px;font-weight:700;color:#0057FF;
                letter-spacing:0.16em;text-transform:uppercase;margin:0 0 20px;">
        ◆ WHAT HAPPENS NEXT
      </p>

      <!-- Step 1 -->
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:16px;">
        <tr>
          <td width="40" valign="top" style="padding-top:1px;">
            <div style="width:30px;height:30px;
                        background:linear-gradient(135deg,#0057FF,#00B4D8);
                        border-radius:50%;text-align:center;line-height:30px;
                        font-size:13px;font-weight:800;color:#FFFFFF;
                        box-shadow:0 4px 10px rgba(0,87,255,0.30);">1</div>
          </td>
          <td>
            <p style="font-size:14px;color:#0F172A;font-weight:700;margin:0 0 3px;">
              I Review Your Brief</p>
            <p style="font-size:13px;color:#64748B;margin:0;line-height:1.55;">
              I personally read every request within 24 hours and assess scope, feasibility, and timelines.</p>
          </td>
        </tr>
      </table>

      <!-- Step 2 -->
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:16px;">
        <tr>
          <td width="40" valign="top" style="padding-top:1px;">
            <div style="width:30px;height:30px;
                        background:linear-gradient(135deg,#0057FF,#00B4D8);
                        border-radius:50%;text-align:center;line-height:30px;
                        font-size:13px;font-weight:800;color:#FFFFFF;
                        box-shadow:0 4px 10px rgba(0,87,255,0.30);">2</div>
          </td>
          <td>
            <p style="font-size:14px;color:#0F172A;font-weight:700;margin:0 0 3px;">
              I Reach Out to You</p>
            <p style="font-size:13px;color:#64748B;margin:0;line-height:1.55;">
              Expect a reply at <span style="color:#0057FF;font-weight:600;">{email}</span> with a quote or a quick clarification call.</p>
          </td>
        </tr>
      </table>

      <!-- Step 3 -->
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:28px;">
        <tr>
          <td width="40" valign="top" style="padding-top:1px;">
            <div style="width:30px;height:30px;
                        background:linear-gradient(135deg,#00C16A,#00B4D8);
                        border-radius:50%;text-align:center;line-height:30px;
                        font-size:13px;font-weight:800;color:#FFFFFF;
                        box-shadow:0 4px 10px rgba(0,193,106,0.30);">3</div>
          </td>
          <td>
            <p style="font-size:14px;color:#0F172A;font-weight:700;margin:0 0 3px;">
              Precision Delivered ✓</p>
            <p style="font-size:13px;color:#64748B;margin:0;line-height:1.55;">
              We agree on scope, timeline, and cost — then I build and deliver production-ready files.</p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- CTA BUTTON -->
  <tr>
    <td style="padding:0 40px 32px;text-align:center;">
      <a href="https://wa.me/917995393704"
         style="display:inline-block;
                background:linear-gradient(135deg,#0057FF,#00B4D8);
                color:#FFFFFF;font-size:15px;font-weight:700;
                padding:14px 38px;border-radius:50px;
                box-shadow:0 6px 22px rgba(0,87,255,0.35);
                letter-spacing:0.02em;">
        💬 Chat on WhatsApp →
      </a>
      <p style="font-size:12px;color:#94A3B8;margin:12px 0 0;">
        Or just reply to this email — I'll get it.
      </p>
    </td>
  </tr>

  <!-- FOOTER -->
  <tr>
    <td style="background:#F8FAFF;border-top:1px solid #E2E8F0;
               padding:20px 40px;text-align:center;">
      <p style="font-size:13px;font-weight:700;color:#0F172A;margin:0 0 4px;">
        Ajay Kumar · AK 3D CAD Solutions
      </p>
      <p style="font-size:12px;color:#94A3B8;margin:0 0 8px;">
        Mechanical Design Engineer · SolidWorks · Creo · CATIA V5
      </p>
      <p style="font-size:11px;color:#CBD5E1;margin:0;">
        📍 India &nbsp;·&nbsp; 📞 +91 79953 93704 &nbsp;·&nbsp;
        <a href="mailto:ajaykumarvenuturumilli@gmail.com"
           style="color:#0057FF;">ajaykumarvenuturumilli@gmail.com</a>
      </p>
      <p style="font-size:10px;color:#CBD5E1;margin:10px 0 0;">
        You're receiving this because you submitted a project request at akcadsolutions.page.gd
      </p>
    </td>
  </tr>

  <!-- BOTTOM ACCENT -->
  <tr>
    <td style="height:3px;background:linear-gradient(90deg,#0057FF,#00B4D8,#00C16A);"></td>
  </tr>

</table>
</td></tr>
</table>
</body>
</html>"""


# ══════════════════════════════════════════════════════════════════
#  DEVELOPER NOTIFICATION EMAIL
#  Sent to Ajay with full lead details + quick reply
# ══════════════════════════════════════════════════════════════════

def dev_email(name: str, email: str, company: str, service: str, project: str) -> str:
    ts = datetime.utcnow().strftime("%d %b %Y · %H:%M UTC")
    company_row = ""
    if company:
        company_row = f"""
        <tr>
          <td style="padding:0 40px 12px;">
            <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
                   style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
              <tr>
                <td width="52" style="padding:14px;">
                  <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                              text-align:center;line-height:38px;font-size:17px;">🏭</div>
                </td>
                <td style="padding:14px 14px 14px 0;">
                  <p style="font-size:10px;color:#94A3B8;text-transform:uppercase;
                            letter-spacing:0.12em;margin:0 0 3px;">Company / Firm</p>
                  <p style="font-size:15px;color:#1E293B;font-weight:600;margin:0;">{company}</p>
                </td>
              </tr>
            </table>
          </td>
        </tr>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>New Project Lead — {name}</title>
<style>
  body,table,td,p,a{{margin:0;padding:0;}}
  body{{-webkit-text-size-adjust:100%;background:#F1F5F9;font-family:Arial,sans-serif;}}
  table{{border-collapse:collapse;}}
  a{{text-decoration:none;}}
  @media only screen and (max-width:600px){{
    .outer{{padding:16px 0 !important;}}
    .card{{border-radius:0 !important;}}
    .hero-pad{{padding:32px 20px 24px !important;}}
    .body-pad{{padding:0 20px 20px !important;}}
    .btn-row td{{display:block !important;width:100% !important;padding:5px 0 !important;}}
  }}
</style>
</head>
<body style="background:#F1F5F9;margin:0;padding:0;">

<!-- Preheader -->
<div style="display:none;max-height:0;overflow:hidden;font-size:1px;color:#F1F5F9;">
  📐 New CAD project lead from {name} — {service} · Reply within 24 hrs!
</div>

<table width="100%" cellpadding="0" cellspacing="0" role="presentation"
       style="background:#F1F5F9;padding:40px 16px;" class="outer">
<tr><td align="center">

<table width="600" cellpadding="0" cellspacing="0" role="presentation" class="card"
       style="background:#FFFFFF;border-radius:20px;
              box-shadow:0 4px 24px rgba(0,30,80,0.10),0 1px 4px rgba(0,30,80,0.06);
              overflow:hidden;max-width:100%;">

  <!-- TOP ACCENT BAR — green tones for "new lead" feel -->
  <tr>
    <td style="height:4px;background:linear-gradient(90deg,#00C16A 0%,#00B4D8 50%,#0057FF 100%);"></td>
  </tr>

  <!-- HERO -->
  <tr>
    <td class="hero-pad"
        style="padding:40px 40px 28px;text-align:center;
               background:linear-gradient(160deg,#E6FBF1 0%,#FFFFFF 60%);">
      <div style="width:64px;height:64px;margin:0 auto 18px;
                  background:linear-gradient(135deg,#00A558,#00C16A);
                  border-radius:18px;text-align:center;line-height:64px;font-size:26px;
                  box-shadow:0 8px 28px rgba(0,193,106,0.30);">📐</div>

      <p style="font-size:11px;font-weight:700;color:#00A558;
                letter-spacing:0.18em;text-transform:uppercase;margin:0 0 8px;">
        NEW PROJECT LEAD · ACTION REQUIRED
      </p>
      <h1 style="font-size:26px;font-weight:800;color:#0F172A;
                 line-height:1.25;margin:0 0 8px;">
        Someone sent a CAD brief!
      </h1>
      <p style="font-size:13px;color:#64748B;margin:0;">
        Received {ts}
      </p>
    </td>
  </tr>

  <!-- DIVIDER -->
  <tr><td style="padding:0 40px;">
    <div style="height:1px;background:linear-gradient(90deg,transparent,#E2E8F0,transparent);"></div>
  </td></tr>

  <!-- LEAD LABEL -->
  <tr>
    <td style="padding:24px 40px 14px;">
      <p style="font-size:10px;font-weight:700;color:#00A558;
                letter-spacing:0.16em;text-transform:uppercase;margin:0;">
        ◆ LEAD DETAILS
      </p>
    </td>
  </tr>

  <!-- Name -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                        text-align:center;line-height:38px;font-size:17px;">👤</div>
          </td>
          <td style="padding:14px 14px 14px 0;">
            <p style="font-size:10px;color:#94A3B8;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;">Full Name</p>
            <p style="font-size:16px;color:#1E293B;font-weight:700;margin:0;">{name}</p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- Email with reply shortcut -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;border:1px solid #E8EDF5;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;background:#F0F4FF;border-radius:10px;
                        text-align:center;line-height:38px;font-size:17px;">✉️</div>
          </td>
          <td style="padding:14px 8px 14px 0;">
            <p style="font-size:10px;color:#94A3B8;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;">Email Address</p>
            <a href="mailto:{email}"
               style="font-size:15px;color:#0057FF;font-weight:600;display:block;">{email}</a>
          </td>
          <td width="88" style="padding:14px 14px 14px 0;text-align:right;">
            <a href="mailto:{email}?subject=Re%3A Your CAD Project Request"
               style="display:inline-block;background:#EEF3FF;color:#0057FF;
                      font-size:11px;font-weight:700;
                      padding:7px 13px;border-radius:8px;border:1px solid #BFCEFF;
                      white-space:nowrap;">
              Reply ↗
            </a>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  {company_row}

  <!-- Service — highlighted green -->
  <tr>
    <td style="padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="border-radius:12px;background:linear-gradient(135deg,#E6FBF1,#D1FAE5);
                    border:1.5px solid #86EFAC;overflow:hidden;">
        <tr>
          <td width="52" style="padding:14px;">
            <div style="width:38px;height:38px;
                        background:linear-gradient(135deg,#00A558,#00C16A);
                        border-radius:10px;text-align:center;line-height:38px;font-size:17px;
                        box-shadow:0 4px 12px rgba(0,193,106,0.30);">🔧</div>
          </td>
          <td style="padding:14px 14px 14px 0;">
            <p style="font-size:10px;color:#00A558;text-transform:uppercase;
                      letter-spacing:0.12em;margin:0 0 3px;font-weight:700;">Service Requested</p>
            <p style="font-size:15px;color:#065F46;font-weight:700;margin:0;">{service}</p>
          </td>
          <td width="60" style="padding:14px 14px 14px 0;text-align:right;">
            <span style="display:inline-block;background:#00C16A;color:#FFFFFF;
                         font-size:10px;font-weight:800;
                         padding:5px 10px;border-radius:20px;
                         letter-spacing:0.08em;text-transform:uppercase;">NEW</span>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- Project details -->
  <tr>
    <td style="padding:0 40px 28px;">
      <p style="font-size:10px;font-weight:700;color:#94A3B8;
                letter-spacing:0.14em;text-transform:uppercase;margin:0 0 10px;">
        MESSAGE FROM CLIENT
      </p>
      <div style="background:#F8FAFF;border-radius:12px;border:1px solid #E2E8F0;
                  padding:18px 20px;border-left:3px solid #00C16A;">
        <p style="font-size:14px;color:#475569;line-height:1.75;margin:0;
                  white-space:pre-wrap;">{project}</p>
      </div>
    </td>
  </tr>

  <!-- DIVIDER -->
  <tr><td style="padding:0 40px;">
    <div style="height:1px;background:linear-gradient(90deg,transparent,#E2E8F0,transparent);"></div>
  </td></tr>

  <!-- QUICK ACTIONS -->
  <tr>
    <td style="padding:24px 40px 28px;">
      <p style="font-size:10px;font-weight:700;color:#00A558;
                letter-spacing:0.16em;text-transform:uppercase;margin:0 0 16px;">
        ⚡ QUICK ACTIONS
      </p>
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" class="btn-row">
        <tr>
          <td style="padding-right:8px;">
            <a href="mailto:{email}?subject=Re%3A Your CAD Project Request&body=Hi {name}%2C%0A%0AThanks for sending in your brief! I've reviewed your request for {service} and I'd love to discuss the details.%0A%0ABest regards%2C%0AAjay Kumar%0AAK 3D CAD Solutions"
               style="display:block;
                      background:linear-gradient(135deg,#0057FF,#00B4D8);
                      color:#FFFFFF;font-size:14px;font-weight:700;
                      padding:13px 18px;border-radius:12px;text-align:center;
                      box-shadow:0 4px 16px rgba(0,87,255,0.30);">
              ✉️ Reply to {name}
            </a>
          </td>
          <td style="padding-left:8px;">
            <a href="https://wa.me/{email}"
               style="display:block;background:#F8FAFF;color:#0F172A;
                      font-size:14px;font-weight:600;
                      padding:13px 18px;border-radius:12px;text-align:center;
                      border:1.5px solid #E2E8F0;">
              💬 WhatsApp Client
            </a>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- RESPONSE REMINDER -->
  <tr>
    <td style="padding:0 40px 28px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation"
             style="background:linear-gradient(135deg,#EEF3FF,#E0F2FF);
                    border-radius:12px;border:1px solid #BFCEFF;overflow:hidden;">
        <tr>
          <td width="48" style="padding:14px 8px 14px 16px;font-size:22px;line-height:1;">⏱</td>
          <td style="padding:14px 16px 14px 4px;">
            <p style="font-size:13px;color:#0039B3;font-weight:700;margin:0 0 2px;">
              Reply within 24 hours</p>
            <p style="font-size:12px;color:#64748B;margin:0;line-height:1.5;">
              Fast responses build trust and close projects. Don't let this lead go cold!
            </p>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- FOOTER -->
  <tr>
    <td style="background:#F8FAFF;border-top:1px solid #E2E8F0;
               padding:20px 40px;text-align:center;">
      <p style="font-size:13px;font-weight:700;color:#0F172A;margin:0 0 4px;">
        AK 3D CAD Solutions · Internal Notification
      </p>
      <p style="font-size:11px;color:#CBD5E1;margin:0;">
        🔒 Sent automatically when a project form is submitted at akcadsolutions.page.gd
      </p>
    </td>
  </tr>

  <!-- BOTTOM ACCENT -->
  <tr>
    <td style="height:3px;background:linear-gradient(90deg,#00C16A,#00B4D8,#0057FF);"></td>
  </tr>

</table>
</td></tr>
</table>
</body>
</html>"""


# ══════════════════════════════════════════════════════════════════
#  SINGLE ROUTE
# ══════════════════════════════════════════════════════════════════

@app.post("/submit-request")
async def submit_request(data: ProjectRequest):
    """
    Handles project enquiries from the AK CAD Solutions contact form.
    Sends:
      1. A confirmation email to the client.
      2. A lead notification email to Ajay Kumar (developer).
    """
    company = data.company or ""

    # 1 — Confirmation to client
    send_email(
        to_email=data.email,
        subject="Project Request Received — AK 3D CAD Solutions",
        html=client_email(data.name, data.email, company, data.service, data.project),
    )

    # 2 — Lead alert to developer
    send_email(
        to_email=DEVELOPER_EMAIL,
        subject=f"📐 New CAD Lead: {data.name} — {data.service}",
        html=dev_email(data.name, data.email, company, data.service, data.project),
    )

    return {"status": "emails sent successfully"}