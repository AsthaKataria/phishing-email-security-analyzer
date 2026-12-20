from dns_analyzer import analyze_domain
import streamlit as st
from phishing_detector import analyze_email
from email_header_analyzer import analyze_email_header

# Page configuration
st.set_page_config(
    page_title="Phishing Email Detector",
    page_icon="🛡️",
    layout="centered"
)

# Application heading
st.title("🛡️ Phishing Email Detection System")

st.write(
    "Analyze email content and identify "
    "potential phishing indicators."
)

st.divider()

# Email input
email = st.text_area(
    "Paste your email content here:",
    height=200,
    placeholder="Paste an email message..."
)

# Analyze button
if st.button("Analyze Email"):

    if email.strip():

        result = analyze_email(email)

        st.subheader("Analysis Results")

        st.metric(
            "Risk Score",
            f"{result['risk_score']}/100"
        )

        if result["risk_level"] == "High Risk":
            st.error("High Risk Detected")

        elif result["risk_level"] == "Medium Risk":
            st.warning("Medium Risk Detected")

        else:
            st.success("Low Risk Detected")

        st.subheader("Detection Findings")

        if result["findings"]:
            for finding in result["findings"]:
                st.write("⚠️", finding)
        else:
            st.write("No suspicious indicators detected.")

        st.subheader("Extracted URLs")
        st.subheader("Extracted Domains")

        if result["domains"]:
            for domain in result["domains"]:
                st.write("🌐", domain)
        else:
            st.write("No domains found.")

        if result["urls"]:
            for url in result["urls"]:
                st.write(url)
        else:
            st.write("No URLs found.")

        st.info(
            "This tool uses basic rule-based detection. "
            "Results are indicative, not a definitive "
            "security verdict."
        )

    else:
        st.warning("Please enter email content first.")

st.header("Email Domain Security Analysis")

domain = st.text_input(
    "Enter a domain to analyse",
    placeholder="example.com"
)

if st.button("Analyse Domain"):
    if domain.strip():
        try:
            result = analyze_domain(domain.strip())

            st.subheader("SPF Records")
            st.write(result["spf"])

            st.subheader("DMARC Records")
            st.write(result["dmarc"])

            st.subheader("MX Records")
            st.write(result["mx"])

        except Exception as error:
            st.error(f"Analysis failed: {error}")
    else:
        st.warning("Please enter a domain.")

st.header("Email Header Analysis")

header_text = st.text_area(
    "Paste raw email headers here",
    height=250,
    placeholder="From: sender@example.com\nReply-To: ..."
)

if st.button("Analyse Email Headers"):
    if header_text.strip():
        result = analyze_email_header(header_text)

        st.subheader("Extracted Header Information")

        for key, value in result.items():
            st.write(f"**{key.upper()}:** {value}")

        if (
            result["reply_to"] != "Not found"
            and result["from"] != "Not found"
            and result["reply_to"] != result["from"]
        ):
            st.warning(
                "From and Reply-To addresses differ. "
                "Investigate this mismatch."
            )
    else:
        st.warning("Please paste email headers.")        