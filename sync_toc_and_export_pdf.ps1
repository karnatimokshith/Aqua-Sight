$docxPath = "C:\Users\chait\IDV Project\AquaSight_Full_Project_Report.docx"
$pdfPath  = "C:\Users\chait\IDV Project\AquaSight_Full_Project_Report.pdf"
$mapPath  = "C:\Users\chait\IDV Project\report_page_map.json"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docxPath, $false, $true)
    $doc.Repaginate()

    $totalPages = $doc.ComputeStatistics(2) # wdStatisticPages
    Write-Output "PASS1_TOTAL_PAGES: $totalPages"

    $pageMap = @{}
    foreach ($p in $doc.Paragraphs) {
        $txt = $p.Range.Text.Trim()
        if (-not $txt) { continue }
        # wdActiveEndAdjustedPageNumber = 1
        $adjPage = [int]$p.Range.Information(1)
        # wdActiveEndSectionNumber = 2
        $secNum = [int]$p.Range.Information(2)

        # Capture Table A.1 on Front Matter too
        if ($txt -match '^Table A\.1\.') {
            $pageMap["Table A.1"] = $adjPage
        }

        # Only map body/appendices (Section >= 2) for chapters, sections, figures, tables
        if ($secNum -ge 2) {
            if ($txt -match '^CHAPTER (\d+)$') {
                $ch = $Matches[1]
                $pageMap["CHAPTER $ch"] = $adjPage
            }
            elseif ($txt -match '^(\d+\.\d+)\s+') {
                $secKey = $Matches[1]
                $pageMap[$secKey] = $adjPage
            }
            elseif ($txt -eq 'REFERENCES') {
                $pageMap["REF"] = $adjPage
            }
            elseif ($txt -match '^APPENDIX ([A-F]):') {
                $appKey = "APP_" + $Matches[1]
                $pageMap[$appKey] = $adjPage
            }
            elseif ($txt -match '^Figure (\d+\.\d+)\.') {
                $figKey = "Fig " + $Matches[1]
                $pageMap[$figKey] = $adjPage
            }
            elseif ($txt -match '^Table ([A-Z0-9]+\.\d+)\.') {
                $tblKey = "Table " + $Matches[1]
                $pageMap[$tblKey] = $adjPage
            }
        }
    }

    # Map CHAPTER X: TITLE labels used in TOC
    if ($pageMap.ContainsKey("CHAPTER 1")) { $pageMap["1.1"] = $pageMap["CHAPTER 1"] }

    $pageMap | ConvertTo-Json -Depth 3 | Set-Content -Path $mapPath -Encoding UTF8
    $doc.Close(0)
    Write-Output "SAVED_PAGE_MAP"
}
finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
