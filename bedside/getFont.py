import pikepdf

pdf = pikepdf.open('trigger.pdf')

page = pdf.pages[0]
print(page.Resources.Font.keys())
