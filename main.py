
from detector import analyze_email
from datetime import datetime

print("\n================================")
print("          PHISHGUARD")
print("    EMAIL PHISHING DETECTOR")
print("================================")

print("\nPaste your email content below.")
print("Type END on a new line when finished.\n")

email_lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    email_lines.append(line)

email = "\n".join(email_lines)

if not email.strip():
    print("\nNo email content entered.")
    exit()

score, risk, findings = analyze_email(email)

print("\n========== ANALYSIS ==========")

if findings:
    for finding in findings:
        print("[!] " + finding)
else:
    print("[+] No suspicious indicators found.")

print("\nRisk Score:", score)
print("Risk Level:", risk)

print("\n==============================")

# Generate report
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = "reports/report_" + timestamp + ".txt"

with open(filename, "w") as report:
    report.write("PHISHGUARD ANALYSIS REPORT\n")
    report.write("=========================\n\n")
    report.write("Email Content:\n")
    report.write(email + "\n\n")
    report.write("Risk Score: " + str(score) + "\n")
    report.write("Risk Level: " + risk + "\n\n")

    report.write("Findings:\n")

    for finding in findings:
        report.write("- " + finding + "\n")

print("\nReport saved successfully!")
print("Location:", filename)

print("\n========== COMPLETE ==========")

