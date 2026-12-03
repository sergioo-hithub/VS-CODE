$alumnos = import-csv -Path SOR\alumnos.csv -Delimiter ";"
$alumnos[138]
$alumnos[197].nombre
$alumnos[109].primer_apellido
$alumnos[31].grupo
$alumnos[67].edad
"$($alumnos[183].nombre) $($alumnos[183].primer_apellido) $($alumnos[183].segundo_apellido) su edad es de $($alumnos[183].edad) anios y pertenece al grupo $($alumnos[183].grupo)"