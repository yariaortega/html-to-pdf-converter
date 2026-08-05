from weasyprint import HTML, CSS

# Convert HTML file to PDF
HTML('document.html').write_pdf('output.pdf')

# With external CSS
HTML('document.html').write_pdf(
    'output.pdf',
    stylesheets=[CSS('styles.css')]
)

# From a string instead of a file
html_content = """
<!DOCTYPE html>
<html>
<head><title>My Doc</title></head>
<body>
    <h1>Hello World</h1>
    <p>This becomes a PDF.</p>
</body>
</html>
"""
HTML(string=html_content).write_pdf('output.pdf')