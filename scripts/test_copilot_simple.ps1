# Test Copilot CLI with a simple prompt
Write-Host "Testing Copilot CLI with a simple prompt..." -ForegroundColor Cyan
Write-Host ""

$testPrompt = @"
Please respond with: "Copilot CLI is working correctly!"
"@

Write-Host "Sending prompt to Copilot CLI..." -ForegroundColor Yellow
Write-Host ""

# Try piping to copilot
$testPrompt | copilot

Write-Host ""
Write-Host "Test complete!" -ForegroundColor Green
