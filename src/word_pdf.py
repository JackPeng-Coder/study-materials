import win32com.client, os, sys
sys.stdout.reconfigure(encoding='utf-8')
inp=os.path.abspath(sys.argv[1]); out=os.path.abspath(sys.argv[2])
word=win32com.client.DispatchEx('Word.Application')
word.Visible=False; word.DisplayAlerts=0
doc=word.Documents.Open(inp, ReadOnly=False)
try:
    # update all fields in main story and headers/footers/tables
    for story in doc.StoryRanges:
        doc.Fields.Update()
    doc.Fields.Update()
    # update TOC fields explicitly
    for i in range(1, doc.TablesOfContents.Count+1):
        doc.TablesOfContents(i).Update()
    doc.Repaginate()
    doc.Save()
    doc.ExportAsFixedFormat(out, 17)
finally:
    doc.Close(False)
    word.Quit()
print('converted', out)
