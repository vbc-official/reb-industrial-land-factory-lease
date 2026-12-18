<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-industrial-land-factory-lease.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-industrial-land-factory-lease'
)

$ErrorActionPreference = 'Stop'
$SkillId = '346'
$SkillSlug = 'reb-industrial-land-factory-lease'
$RepoUrl = 'https://github.com/vbc-official/reb-industrial-land-factory-lease.git'

$RequiredInputs = @(
    @{ Field = 'Nhu cầu sản xuất của bên thuê'; Detail = 'Ngành nghề sản xuất (mã VSIC), diện tích đất/xưởng cần thuê, nhu cầu công suất điện (kVA), nước, xử lý nước thải và tải trọng sàn.' },
    @{ Field = 'Hồ sơ pháp lý của Chủ đầu tư KCN'; Detail = 'Quyết định thành lập KCN, GCN quyền sử dụng đất của KCN, hình thức trả tiền thuê đất của KCN với Nhà nước (một lần hay hàng năm).' },
    @{ Field = 'Dự thảo hợp đồng và bảng giá'; Detail = 'Thỏa thuận giữ đất (MOU), Hợp đồng thuê lại đất/thuê nhà xưởng, phí quản lý hạ tầng, giá điện/nước/xử lý nước thải.' },
    @{ Field = 'Kế hoạch xin giấy phép đầu tư (IRC/ERC)'; Detail = 'Dự kiến tiến độ xin cấp IRC, ĐTM/Giấy phép môi trường, GPXD và ngày khởi công dự kiến.' }
)
$Checklist = @(
    'Báo cáo thẩm định pháp lý & hạ tầng Khu công nghiệp / Nhà xưởng xây sẵn.',
    'Bảng so sánh tổng chi phí thuê 5-10 năm (Total Occupancy Cost Model).',
    'Danh mục điều khoản cần đàm phán (Redline Term Sheet) cho MOU và Hợp đồng thuê lại đất/xưởng.',
    'Checklist thủ tục sau ký hợp đồng: IRC -> ERC -> ĐTM/GPMT -> GPXD -> Cấp Sổ hồng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
