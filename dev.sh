#!/usr/bin/env bash
# Development utilities script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_header() {
    echo -e "${GREEN}========================================${NC}"
    echo -e "${GREEN}$1${NC}"
    echo -e "${GREEN}========================================${NC}"
}

print_info() {
    echo -e "${YELLOW}→ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

# Commands
install() {
    print_header "Installing dependencies"
    print_info "Installing main dependencies..."
    pip install -r requirements.txt
    print_success "Main dependencies installed"
    
    print_info "Installing development dependencies..."
    pip install -r requirements-dev.txt
    print_success "Development dependencies installed"
}

format() {
    print_header "Formatting code"
    print_info "Running black..."
    black app tests
    print_success "Black completed"
    
    print_info "Running isort..."
    isort app tests
    print_success "isort completed"
}

lint() {
    print_header "Linting code"
    print_info "Running flake8..."
    flake8 app tests
    print_success "flake8 completed"
    
    print_info "Running pylint..."
    pylint app
    print_success "pylint completed"
}

type_check() {
    print_header "Type checking"
    print_info "Running mypy..."
    mypy app
    print_success "mypy completed"
}

test() {
    print_header "Running tests"
    pytest -v --cov=app --cov-report=html --cov-report=term-missing
    print_success "Tests completed"
}

run() {
    print_header "Running development server"
    print_info "Starting uvicorn server..."
    uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
}

all() {
    format
    lint
    type_check
    test
    print_success "All checks passed!"
}

# Main
case "${1:-help}" in
    install)
        install
        ;;
    format)
        format
        ;;
    lint)
        lint
        ;;
    type-check)
        type_check
        ;;
    test)
        test
        ;;
    run)
        run
        ;;
    all)
        all
        ;;
    *)
        echo "Usage: $0 {install|format|lint|type-check|test|run|all}"
        echo ""
        echo "Commands:"
        echo "  install     Install dependencies"
        echo "  format      Format code with black and isort"
        echo "  lint        Lint code with flake8 and pylint"
        echo "  type-check  Type check with mypy"
        echo "  test        Run tests with pytest"
        echo "  run         Run development server"
        echo "  all         Run all checks"
        exit 1
        ;;
esac
