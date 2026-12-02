# Copia los entregables de datos\salida a la carpeta de entrega de OneDrive, organizados por carpetas.
# Solo copia y sobrescribe los ficheros del mismo nombre; no borra nada de la carpeta de destino.
# Uso (desde la raíz del repositorio):
#   powershell -ExecutionPolicy Bypass -File scripts\entrega.ps1
#   powershell -ExecutionPolicy Bypass -File scripts\entrega.ps1 -Destino "D:\otra\carpeta"
param(
    [string]$Destino = "$env:USERPROFILE\OneDrive - AYESA\TELECOMUNICACIONES - TELECO\T4\PTT4\ENTREGA"
)
$ErrorActionPreference = 'Stop'
$Raiz = Split-Path -Parent $PSScriptRoot
$Salida = Join-Path $Raiz 'datos\salida'

$Mapa = [ordered]@{
    '01_Anejos'          = @('PTT4-AYEL-PCD-GEN-ANE-INS-COM-GEN-0000-V00-COMUNICAC.docx',
                             'PTT4-AYEL-PCD-GEN-ANE-INS-BMS-GEN-0000-V00-ANEJOBMS.docx')
    '02_Pliego'          = @()
    '03_Planos'          = @('PTT4_Plano_seguridad_P00.pdf', 'PTT4_Plano_puertas_accesos_P00.pdf',
                             'PTT4_Plano_camaras_exteriores.pdf', 'PTT4_Plano_volumetricos_P00.pdf',
                             'PTT4_Plano_megafonia_P00.pdf', 'PTT4_Plano_bandejas.pdf')
    '04_Presupuesto'     = @('PTT4_Partida_CT_SIGIDEL_descompuesta.xlsx')
    '05_Calculos'        = @('PTT4_Dimensionado_SEG_COM_MEG_calculos.xlsx', 'PTT4_Cables_y_bandejas.xlsx',
                             'PTT4_Plano_camaras_exteriores.xlsx', 'PTT4_Plano_volumetricos_P00.xlsx',
                             'PTT4_Plano_megafonia_P00.xlsx', 'PTT4_Plano_bandejas.xlsx')
    '06_Listados'        = @('PTT4_Listado_de_puntos.xlsx', 'PTT4_Inventario_alcance.xlsx')
    '07_BIM'             = @('PTT4_Elementos_seguridad_P00.xlsx', 'PTT4_Comentarios_COM_SEG_SCI_para_BIM.xlsx')
}

foreach ($carpeta in $Mapa.Keys) {
    $dir = Join-Path $Destino $carpeta
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    foreach ($f in $Mapa[$carpeta]) {
        $origen = Join-Path $Salida $f
        if (Test-Path $origen) {
            Copy-Item -Path $origen -Destination $dir -Force
            Write-Host "  $carpeta\$f"
        } else {
            Write-Warning "No existe $f (¿falta regenerar con los scripts?)"
        }
    }
}
Copy-Item -Path (Join-Path $Raiz 'docs\entrega_LEEME.md') -Destination (Join-Path $Destino 'LEEME.md') -Force
Write-Host "Entregables copiados en $Destino"
