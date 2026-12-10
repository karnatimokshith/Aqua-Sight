$docxPath = "C:\Users\chait\IDV Project\AquaSight_Full_Project_Report_Final.docx"
$pdfPath  = "C:\Users\chait\IDV Project\AquaSight_Full_Project_Report_Final.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docxPath, $false, $true)
    $doc.Repaginate()
    $totalPages = $doc.ComputeStatistics(2)
    Write-Output "TOTAL_PAGES: $totalPages"
    $doc.ExportAsFixedFormat($pdfPath, 17)
    $doc.Close(0)
    Write-Output "EXPORTED_PDF_SUCCESS"
}
finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
