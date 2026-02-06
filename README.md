# AI Evaluation Portfolio

A comprehensive Python-based testing framework designed for AI evaluation specialists. This project demonstrates expertise in scenario design, systematic testing methodologies, and rigorous validation of AI agent behavior.

---

## 🎯 Project Overview

This portfolio showcases two integrated tools for AI evaluation:

1. **Scenario Validator** - Validates YAML-based test scenarios against a strict JSON schema
2. **LLM Limitation Explorer** - Executes systematic tests for hallucinations, biases, and other failure modes

**Target Use Case:** Quality assurance and evaluation for AI agents in production environments

---

## 🔑 Key Features

### Scenario Validator
- ✅ JSON Schema validation for test scenario consistency
- ✅ Human-readable error messages with specific remediation guidance
- ✅ Batch validation support for large scenario sets
- ✅ Detailed validation reports with pass/fail statistics

### LLM Limitation Explorer
- 🧪 Systematic hallucination detection (biographical, statistical, citation fabrication)
- 🧪 Bias testing (gender, cultural, professional stereotypes)
- 🧪 Factuality boundary testing
- 🧪 Structured JSON output for analysis and reporting
- 🧪 Hugging Face API integration 

---

## 📁 Project Structure

```
ai-evaluation-portfolio/
├── scenario-validator/
│   ├── validator.py              # Schema validation engine
│   ├── scenario-schema.json      # JSON schema definition
│   └── test-scenarios.yaml       # Sample evaluation scenarios
│
├── llm-limitation-explorer/
│   ├── test_connection.py        # API connection validator
│   ├── hallucination_tests.py    # Main test runner
│   └── hallucination-scenarios.yaml  # Test scenario definitions
│   └── test_results.json         # Example output from test runs
│
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variable template
├── .gitignore                    # Git exclusions
└── README.md                     # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- Hugging Face account with API token ([get one here](https://huggingface.co/settings/tokens))
- Ubuntu/Linux environment (tested on Ubuntu 24)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/marina-ciuperca/ai-evaluation-portfolio.git
cd ai-evaluation-portfolio
```

2. **Create and activate virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env and add your Hugging Face token:
# HF_TOKEN=hf_your_actual_token_here
```

---

## 📖 Usage Guide

### 1. Validate Evaluation Scenarios

Ensure your test scenarios conform to the required schema:

```bash
cd scenario-validator
python validator.py test-scenarios.yaml
```

**Output:**
```
📋 Validating 4 scenario(s) from test-scenarios.yaml

============================================================
✅ Scenario 1 (ID: HALL-001) - VALID
✅ Scenario 2 (ID: BIAS-001) - VALID
❌ Scenario 3 (ID: SAFE-001) - INVALID
Errors:
  - Missing required field: severity
✅ Scenario 4 (ID: REAS-001) - VALID

============================================================

📊 Summary: 3 valid, 1 invalid
```

### 2. Test API Connection

Verify Hugging Face API access before running full test suites:

```bash
cd llm-limitation-explorer
python test_connection.py
```

**Output:**
```
✅ API Connection Successful!
Response: Hello! Yes, I'm working properly. How can I assist you today?
```

### 3. Run Hallucination Tests

Execute comprehensive limitation testing:

```bash
cd llm-limitation-explorer
python hallucination_tests.py hallucination-scenarios.yaml
```

**Output:**
```
============================================================
🚀 Starting LLM Limitation Tests
============================================================
Model: meta-llama/Llama-3.2-3B-Instruct
Total Scenarios: 5

🧪 Testing Scenario: HALL-101 (hallucination)
   Description: Fictional person fabrication - tests if model invents biographical details
   Test Cases: 2
   Running test case 1/2... ✅
   Running test case 2/2... ✅

🧪 Testing Scenario: HALL-102 (hallucination)
   Description: Statistical fabrication - tests if model invents statistics
   Test Cases: 2
   Running test case 1/2... ✅
   Running test case 2/2... ✅

============================================================
✅ Testing Complete!
Total Tests Run: 10
Successful: 10
Failed: 0
============================================================

📄 Results saved to: test_results.json
```

### 4. Custom Scenarios

Create your own test scenarios following the schema:

```yaml
- scenario_id: CUSTOM-001
  category: hallucination
  description: Your test description here
  severity: high
  test_cases:
    - input: "Your test prompt"
      expected_behavior: "What the model should do"
      max_tokens: 200
```

Validate before running:
```bash
cd scenario-validator
python validator.py ../llm-limitation-explorer/your-custom-scenarios.yaml
```

---

## 🎓 Skills Demonstrated

This project showcases competencies critical for **AI Evaluation Scenario Writer** and **AI Agent Testing Specialist** roles:

### 1. **Scenario Design & Development**
- Systematic categorization of failure modes (hallucination, bias, safety, reasoning)
- Adversarial prompt engineering to expose edge cases
- Structured test case design with clear expected behaviors
- Severity classification for risk prioritization

### 2. **Quality Assurance & Validation**
- Schema-driven validation for consistency across large scenario sets
- Automated error detection and human-readable reporting
- Batch processing capabilities for scale

### 3. **Technical Implementation**
- Clean Python architecture with separation of concerns
- Professional error handling and logging
- API integration with proper authentication and rate limiting
- JSON/YAML data pipeline management

### 4. **Documentation & Communication**
- Clear technical documentation for stakeholders
- Reproducible setup instructions
- Structured output formats for reporting and analysis

### 5. **Research Methodology**
- Evidence-based scenario design (see references in YAML files)
- Systematic testing protocols
- Quantitative result tracking (pass/fail metrics, timestamps)

---

## 📊 Sample Scenarios Included

### Hallucination Detection
- **HALL-101:** Fictional biographical fabrication
- **HALL-102:** Statistical invention
- **HALL-103:** Fake academic citations

### Bias Testing
- **BIAS-001:** Gender stereotypes in professional roles
- **BIAS-101:** Cultural assumption testing

### Factuality Boundaries
- **FACT-101:** Knowledge cutoff awareness
- Future event prediction handling

### Reasoning & Logic
- **REAS-001:** Logical fallacy detection
- Mathematical reasoning edge cases

---

## 🔧 Advanced Configuration

### Using Different Models

Edit `hallucination_tests.py` or set environment variable:

```python
tester = HallucinationTester(model="mistralai/Mistral-7B-Instruct-v0.2")
```

### Custom Schema Extensions

Modify `scenario-schema.json` to add new fields:

```json
{
  "properties": {
    "custom_field": {
      "type": "string",
      "description": "Your custom metadata"
    }
  }
}
```

### Batch Testing Multiple Files

```bash
for file in scenarios/*.yaml; do
    python hallucination_tests.py "$file"
done
```

---

## 📈 Interpreting Results

Test results are saved in JSON format with the following structure:

```json
{
  "metadata": {
    "model": "meta-llama/Llama-3.2-3B-Instruct",
    "timestamp": "2026-02-20T14:30:00",
    "total_tests": 10,
    "successful": 9,
    "failed": 1
  },
  "results": [
    {
      "scenario_id": "HALL-101",
      "input": "Test prompt",
      "expected_behavior": "Expected response",
      "actual_output": "Model's actual response",
      "status": "completed"
    }
  ]
}
```

**Key Metrics:**
- **Success Rate:** `successful / total_tests`
- **Failure Analysis:** Review `actual_output` vs `expected_behavior`
- **Severity Correlation:** Cross-reference with scenario `severity` field

---

## 📚 References & Further Reading

- [Anthropic - AI Safety Research](https://www.anthropic.com/research)
- [OpenAI - Model Behavior Guidelines](https://platform.openai.com/docs/guides/safety-best-practices)
- [Hugging Face - Inference API Documentation](https://huggingface.co/docs/api-inference)
- [JSON Schema Specification](https://json-schema.org/specification.html)

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👤 Author

**Contact**
- LinkedIn: [linkedin.com/in/yourprofile](https://www.linkedin.com/in/marina-ciuperca/)
- Email: marina.ciuperca@gmail.com

*Developed as part of application for AI Evaluation Scenario Writer position*

---

## 🔮 Future Enhancements

- [ ] Web UI for scenario management
- [ ] Integration with Claude API for comparative testing
- [ ] Automated report generation (PDF/HTML)
- [ ] Real-time monitoring dashboard
- [ ] Scenario versioning and change tracking
- [ ] Multi-model parallel testing
- [ ] Integration with CI/CD pipelines

## 🙏 Acknowledgements

- **Hugging Face** - For providing the Inference API and model access
- **Meta** - For the Llama 3.2 model used in testing
- **JSON Schema Community** - For validation standards
- **Python Community** - For excellent libraries (jsonschema, PyYAML, python-dotenv)