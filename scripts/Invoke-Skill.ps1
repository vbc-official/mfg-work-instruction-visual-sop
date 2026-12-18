<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-work-instruction-visual-sop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-work-instruction-visual-sop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '292'
$SkillSlug = 'mfg-work-instruction-visual-sop'
$RepoUrl = 'https://github.com/vbc-official/mfg-work-instruction-visual-sop.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin trạm làm việc (Workstation)'; Detail = 'Tên công đoạn, mã máy, mã sản phẩm áp dụng, dụng cụ và bảo hộ lao động (PPE) bắt buộc.' },
    @{ Field = 'Trình tự thao tác chuẩn'; Detail = 'Các bước thực hiện tuần tự từ lúc nhận bán thành phẩm đến khi chuyển giao sang công đoạn tiếp theo.' },
    @{ Field = 'Thông số kỹ thuật và điểm lỗi hay gặp'; Detail = 'Lực siết, nhiệt độ, thời gian giữ, hình ảnh minh họa sản phẩm Đạt (OK) và Không đạt (NG).' },
    @{ Field = 'Hồ sơ đào tạo công nhân hiện tại'; Detail = 'Danh sách công nhân đứng máy, trình độ tay nghề và các điểm hay thao tác sai cần nhấn mạnh.' }
)
$Checklist = @(
    'Mẫu chuẩn (Template) Visual SOP 1 trang và mẫu One-Point Lesson (OPL) thống nhất toàn nhà máy.',
    'Bộ Visual SOP hoàn chỉnh cho các công đoạn trọng yếu đã chụp ảnh thực tế, đánh dấu OK/NG và PPE.',
    'Phiếu kiểm tra xác nhận công nhân hiểu và thao tác đúng theo Visual SOP (Skill Matrix / Training Record).',
    'Kế hoạch rà soát, thu hồi bản lỗi thời và cập nhật Visual SOP khi có thay đổi kỹ thuật (ECN).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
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
