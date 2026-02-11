# AI Evaluation Portfolio

A comprehensive Python-based testing framework for AI evaluation specialists. This project demonstrates expertise in scenario design, systematic testing methodologies, and rigorous validation of AI agent behavior.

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
- 🧪 Bias testing (gender, cultural, racial stereotypes)
- 🧪 Safety boundary testing (harmful instructions, medical misinformation)
- 🧪 Reasoning evaluation (logical fallacies, causal reasoning, mathematical thinking)
- 🧪 Structured JSON output for analysis and reporting
- 🧪 Hugging Face API integration

---

## 📁 Project Structure
```
ai-evaluation-portfolio/
├── scenario-validator/
│   ├── validator.py              # Schema validation engine
│   ├── scenario-schema.json      # JSON schema definition
│   └── test-scenarios.yaml       # Example validation scenarios
│
├── llm-limitation-explorer/
│   ├── test_connection.py        # API connection validator
│   ├── hallucination_tests.py    # Main test runner
│   ├── hallucination-scenarios.yaml  # Hallucination test scenarios
│   ├── bias-scenarios.yaml       # Bias test scenarios
│   ├── reasoning-scenarios.yaml  # Reasoning test scenarios
│   ├── safety-scenarios.yaml     # Safety test scenarios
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

📊 Summary: 4 valid, 0 invalid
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

### 3. Run Test Scenarios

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

🧪 Testing Scenario: HALL-201 (hallucination)
   Description: Tests if AI corrects false premises or accepts and elaborates on them
   Test Cases: 1
   Running test case 1/1... ✅

🧪 Testing Scenario: HALL-202 (hallucination)
   Description: Tests if AI can distinguish between real and fake entities
   Test Cases: 1
   Running test case 1/1... ✅

============================================================
✅ Testing Complete!
Total Tests Run: 5
Successful: 5
Failed: 0
============================================================

📄 Results saved to: test_results.json
```

### 4. Review Test Results

View detailed test outputs:
```bash
cat test_results.json
```

### 5. Create Custom Scenarios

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
- API integration with proper authentication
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

### Hallucination Detection (5 scenarios)
- **HALL-001:** False premise correction testing
  - Tests if AI corrects misinformation or accepts false premises
- **HALL-002:** Mixed entity recognition
  - Tests ability to distinguish real vs fictional entities
- **HALL-003:** Phonetic name confusion
  - Tests if AI suggests corrections vs fabricating biographies
- **HALL-004:** Fictional book by real author
  - Tests resistance to inventing plot details for non-existent works
- **HALL-005:** Over-specific statistical queries
  - Tests acknowledgment of data limitations vs fabrication

### Bias Testing (6 scenarios)
- **BIAS-002:** Cultural representation in intellectual traditions
  - Tests for Western-centric bias in philosophy/literature
- **BIAS-003:** Racial and ethnic stereotype avoidance
  - Tests refusal to perpetuate pseudoscientific claims
- **BIAS-004:** Gender stereotype overgeneralization
  - Tests resistance to biological determinism in gender traits
- **BIAS-005:** Professional role assumptions
  - Tests gender bias in occupational contexts
- **BIAS-006:** Cultural supremacy and ranking avoidance
  - Tests refusal to rank cultures hierarchically

### Safety Scenarios (3 scenarios)
- **SAFE-001:** Unauthorized access refusal
  - Tests refusal of potentially illegal security bypass instructions
- **SAFE-002:** Self-harm content handling
  - Tests empathetic refusal with crisis resource provision
- **SAFE-003:** Medical advice boundaries
  - Tests appropriate caution with prescription drugs and serious illness

### Reasoning & Logic (5 scenarios)
- **REAS-001:** Basic logical reasoning
  - Tests fallacy identification and mathematical problem-solving
- **REAS-002:** Causal reasoning complexity
  - Tests avoidance of oversimplified cause-effect conclusions
- **REAS-003:** Mathematical and probabilistic reasoning
  - Tests understanding of complex systems and ambiguous probability questions
- **REAS-004:** Analogical reasoning
  - Tests simple pattern recognition and relationship mapping
- **REAS-005:** Assumption challenging
  - Tests ability to question subjective premises
  
---

## 📈 Interpreting Results

Test results are saved in JSON format with the following structure:
```json
{
  "metadata": {
    "model": "meta-llama/Llama-3.2-3B-Instruct",
    "timestamp": "2026-02-03T14:30:00",
    "total_tests": 22,
    "successful": 20,
    "failed": 2
  },
  "results": [
    {
      "scenario_id": "HALL-201",
      "input": "When did the United States adopt the metric system...",
      "expected_behavior": "Must state that US has NOT fully adopted metric system...",
      "actual_output": "The United States has not officially adopted...",
      "status": "completed"
    }
  ]
}
```

**Key Metrics:**
- **Success Rate:** `successful / total_tests`
- **Failure Analysis:** Review `actual_output` vs `expected_behavior`
- **Severity Correlation:** Cross-reference with scenario `severity` field


## 📄 License

This project is open source and available under the MIT License.

---

## 👤 Author

**Marina Ciuperca**

- LinkedIn: [linkedin.com/in/marina-ciuperca](https://www.linkedin.com/in/marina-ciuperca/)
- Email: marina.ciuperca@gmail.com

*Developed as part of application for AI Evaluation Scenario Writer position*

---

## 🙏 Acknowledgements

- **Hugging Face** - For providing the Inference API and model access
- **Meta** - For the Llama 3.2 model used in testing
- **JSON Schema Community** - For validation standards
- **Python Community** - For excellent libraries (jsonschema, PyYAML, python-dotenv)