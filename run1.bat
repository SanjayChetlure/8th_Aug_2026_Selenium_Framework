@echo off
call ".venv\Scripts\activate.bat"
pytest -v -s testClasses/SwagLabLoginTest6.py --browser edge  --html=Reports/SwagLabLoginReport.html
pytest -v -s testClasses/SwagLabLoginTest6.py --browser chrome  --html=Reports/SwagLabLoginReport.html
pause
