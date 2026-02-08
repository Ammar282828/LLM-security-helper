import streamlit as st
import google.generativeai as genai
import os

st.title("LLM Security Helper")

# Get API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    api_key = st.text_input("Gemini API Key:", type="password")
    if not api_key:
        st.stop()

# Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-3-pro-preview')

# Part selection
part = st.radio("Select Part:", ["Part 1: Code Security", "Part 2: Spec Vulnerabilities"])

# PART 1: Code → Security Fixes
if part == "Part 1: Code Security":
    st.subheader("Code Security Analysis")
    code_input = st.text_area("Enter code:", height=200)
    
    if st.button("Analyze"):
        if code_input:
            prompt = f"""You are a security expert. Analyze this code for security vulnerabilities.

Code:
```
{code_input}
```

Provide:
1. List of security vulnerabilities found (e.g., SQL injection, XSS, etc.)
2. Recommended fixes for each vulnerability
3. Fixed code example

Focus ONLY on security issues, not general refactoring."""

            response = model.generate_content(prompt)
            st.write("---")
            st.markdown(response.text)

# PART 2: Specs → Vulnerabilities
else:
    st.subheader("Spec Vulnerability Analysis")
    spec_input = st.text_area("Enter app specifications:", height=200)
    
    if st.button("Analyze"):
        if spec_input:
            prompt = f"""You are a security expert specializing in GenAI and Agentic applications.

Application Specifications:
{spec_input}

Analyze potential vulnerabilities and provide:

1. **OWASP Top 10 for LLM Applications** - Map specific vulnerabilities to:
   - LLM01: Prompt Injection
   - LLM02: Insecure Output Handling
   - LLM03: Training Data Poisoning
   - LLM04: Model Denial of Service
   - LLM05: Supply Chain Vulnerabilities
   - LLM06: Sensitive Information Disclosure
   - LLM07: Insecure Plugin Design
   - LLM08: Excessive Agency
   - LLM09: Overreliance
   - LLM10: Model Theft

2. **ATLAS Framework Perspective** - Adversarial threats for AI systems:
   - Reconnaissance attacks
   - Resource development
   - Initial access vulnerabilities
   - Execution risks
   - Persistence threats
   - Defense evasion
   - Impact scenarios

For each vulnerability identified:
- Explain HOW it applies to this specific app
- Provide ACTIONABLE mitigation steps
- Be SPECIFIC to the given specifications

Format clearly with headers and bullet points."""

            response = model.generate_content(prompt)
            st.write("---")
            st.markdown(response.text)