# $alumnos[138]
# $alumnos[197].nombre
# $alumnos[109].primer_apellido
# $alumnos[31].grupo
# $alumnos[67].edad

param($fila)

$alumnos = import-csv -Path SOR\alumnos.csv -Delimiter ";"

"Esta es la fila --> "+$fila

"$($alumnos[$fila].nombre) $($alumnos[$fila].primer_apellido) $($alumnos[$fila].segundo_apellido) su edad es de $($alumnos[$fila].edad) anios y pertenece al grupo $($alumnos[$fila].grupo)"
