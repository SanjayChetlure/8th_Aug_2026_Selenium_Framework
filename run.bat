@echo off
call ".venv\Scripts\activate.bat"
pytest -v -s testClasses/SwagLabProductTest.py --browserName="edge"
pause
