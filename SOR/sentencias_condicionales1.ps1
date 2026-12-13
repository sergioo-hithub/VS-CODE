param($fila)

$alumnos = import-csv -Path .\alumnos.csv -Delimiter ";"


if ($alumnos[$fila].edad -ge 18 ){
    Write-Output "Mayor de edad."
} else {
    Write-Output "Menor de edad."
}