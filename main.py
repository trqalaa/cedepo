import ui

# Hazırladığımız tam HTML kodunu buraya tırnaklar içine yapıştırıyoruz
html_code = """... (Sana en son verdiğim tam HTML kodunu buraya yapıştır) ..."""

v = ui.WebView()
v.load_html(html_code)
v.present('fullscreen', orientations=['landscape'])