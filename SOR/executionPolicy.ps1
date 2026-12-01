$Saludo="Hola PowerShell"

Write-Output $Saludo

$Saludo="Adios PowerShell"

Write-Output $Saludo
# Concatenar cadenas
$name ="John"
$age=45


# EJERCICIOS
$texto = "El usuario $name tiene $age años"
# Muestra la hora del sistema sin que te pida introducir una nueva
Get-Date -Format "HH:mm"
# Muestra la fecha del sistema sin que te pida introducir una nueva
Get-Date -Format "dddd MM/dd/yyyy"
# Limpia la pantalla
clear
# Muestra el directorio activo en el que te encuentras
Get-Location
# Muestra el mensaje con un texto descriptivo donde se indique 
#                         El número de procesadores es 8
# Donde 8 sea el número real de procesadores del equipo 
$Env:NUMBER_OF_PROCESSORS
"El numero de procesadores es $Env:NUMBER_OF_PROCESSORS"
# Muestra el mensaje con un texto descriptivo donde se indique el directorio personal del usuario activo
$Env:HOMEPATH
"El directorio personal de $Env:USERNAME es $Env:HOMEPATH"
# Muestra el mensaje con un texto descriptivo donde se indique el usuario activo

# Muestra el mensaje con un texto descriptivo donde se indique el nombre del equipo

# Muestra el historial de comandos y guardalo en un fichero en el escritorio

# Muestra las propiedades que el sistema almacena de cada proceso que se encuentra en ejecución
