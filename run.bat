@echo off
call ".venv\Scripts\activate.bat"
pytest -v -s testClasses/SwagLabLoginTest5.py --browser edge -n 2 --html=Reports/SwagLabLoginReport.html
pause
