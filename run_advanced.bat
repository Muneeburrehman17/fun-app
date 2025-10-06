@echo off
echo Installing dependencies...
pip install -r requirements_advanced.txt

echo.
echo Starting Advanced Gaming Hub...
streamlit run advanced_fun_app.py --server.port 8502

pause