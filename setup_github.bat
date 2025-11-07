@echo off
echo ========================================
echo GitHub Integration Setup
echo ========================================
echo.

echo Installing dependencies...
pip install agno PyGithub openai python-dotenv rich

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Your GitHub token is already configured in .env
echo.
echo To get started, run:
echo   python github_simple_workflow.py
echo.
echo Or specify a repository:
echo   python github_simple_workflow.py owner/repo
echo.
pause
