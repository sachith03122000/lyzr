#!/bin/bash

# Verification script for Lyzr contributions
# This script verifies all contributions are ready for submission

echo "================================================"
echo "🔍 Verifying Lyzr Contribution Package"
echo "================================================"
echo ""

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check function
check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} Found: $1"
        return 0
    else
        echo -e "${RED}✗${NC} Missing: $1"
        return 1
    fi
}

check_dir() {
    if [ -d "$1" ]; then
        echo -e "${GREEN}✓${NC} Found: $1"
        return 0
    else
        echo -e "${RED}✗${NC} Missing: $1"
        return 1
    fi
}

# Initialize counters
total_checks=0
passed_checks=0

echo "1. Testing Infrastructure"
echo "-------------------------"
check_file "pytest.ini" && ((passed_checks++))
((total_checks++))
check_file ".coveragerc" && ((passed_checks++))
((total_checks++))
check_file "requirements-dev.txt" && ((passed_checks++))
((total_checks++))
check_dir "tests" && ((passed_checks++))
((total_checks++))
check_file "tests/conftest.py" && ((passed_checks++))
((total_checks++))
echo ""

echo "2. Test Files"
echo "-------------"
check_file "tests/unit/test_chatbot.py" && ((passed_checks++))
((total_checks++))
check_file "tests/unit/test_qabot.py" && ((passed_checks++))
((total_checks++))
check_file "tests/unit/test_llm_factory.py" && ((passed_checks++))
((total_checks++))
check_file "tests/unit/test_data_analyzr.py" && ((passed_checks++))
((total_checks++))
check_file "tests/unit/test_pdf_reader_improved.py" && ((passed_checks++))
((total_checks++))
echo ""

echo "3. CI/CD Pipeline"
echo "----------------"
check_file ".github/workflows/tests.yml" && ((passed_checks++))
((total_checks++))
check_file ".github/workflows/code-quality.yml" && ((passed_checks++))
((total_checks++))
check_file ".pre-commit-config.yaml" && ((passed_checks++))
((total_checks++))
echo ""

echo "4. Bug Fixes"
echo "-----------"
check_file "lyzr/utils/pdf_reader_improved.py" && ((passed_checks++))
((total_checks++))
check_file "docs/FIXES.md" && ((passed_checks++))
((total_checks++))
echo ""

echo "5. Documentation"
echo "---------------"
check_file "CONTRIBUTING.md" && ((passed_checks++))
((total_checks++))
check_file "tests/README.md" && ((passed_checks++))
((total_checks++))
check_file "Makefile" && ((passed_checks++))
((total_checks++))
echo ""

echo "6. Examples"
echo "----------"
check_dir "examples/comprehensive_examples" && ((passed_checks++))
((total_checks++))
check_file "examples/comprehensive_examples/README.md" && ((passed_checks++))
((total_checks++))
check_file "examples/comprehensive_examples/data_analyzr_example.py" && ((passed_checks++))
((total_checks++))
check_file "examples/comprehensive_examples/search_agent_example.py" && ((passed_checks++))
((total_checks++))
check_file "examples/comprehensive_examples/summarizer_example.py" && ((passed_checks++))
((total_checks++))
check_file "examples/comprehensive_examples/generator_example.py" && ((passed_checks++))
((total_checks++))
echo ""

echo "================================================"
echo "📊 Verification Results"
echo "================================================"
echo -e "Passed: ${GREEN}$passed_checks${NC}/$total_checks checks"

if [ $passed_checks -eq $total_checks ]; then
    echo -e "${GREEN}✓ All checks passed! Ready to submit.${NC}"
    echo ""
    echo "Next steps:"
    echo "1. Review CONTRIBUTION_GUIDE.md for submission instructions"
    echo "2. Run: git status"
    echo "3. Run: git add <files>"
    echo "4. Run: git commit -m 'Your message'"
    echo "5. Run: git push"
    exit 0
else
    echo -e "${RED}✗ Some checks failed. Please review.${NC}"
    exit 1
fi
