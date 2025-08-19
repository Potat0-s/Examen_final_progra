CREATE DATABASE ExamenFinal
GO

USE ExamenFinal
GO

CREATE TABLE estudiante (
    id INT PRIMARY KEY IDENTITY,
    mensaje TEXT,
    mision_1 TEXT,
    mision_2 TEXT,
    mision_3 TEXT
);
GO

INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('   EL-FUTURO-TE-PERTENECE-A-TI,-CREALO-CON-CADA-DECISION.***', 'Eliminar espacios al inicio.', 'Reemplazar guiones por espacios.', 'Eliminar caracteres especiales al final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('lA pAcIeNcIa Es uNa fOrMa dE eSpErAr aVeNtUrAs.', 'Normalizar espacios dobles.', 'Corregir la capitalizacin del ttulo.', 'Verificar el punto final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('@@@lA-GRANDEZA-NO-NACE,-SE-FORJA-CON-ESFUERZO-Y-DETERMINACIn.$$$', 'Eliminar caracteres especiales al inicio y al final.', 'Reemplazar los guiones por espacios.', 'Capitalizar la primera letra.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('   CADA-DIA-ES-UNA-NUEVA-OPORTUNIDAD-PARA-SER-MEJOR.**', 'Eliminar espacios al inicio.', 'Reemplazar guiones por espacios.', 'Eliminar caracteres especiales al final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('eL cAmInO Al eXiTo Se cOnStRuYe cOn pEqUes pAsOs.', 'Normalizar espacios dobles.', 'Corregir la capitalizacin del ttulo.', 'Verificar el punto final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('###eL-MAYOR-ACTIVO-ES-TU-MENTE,-INVIERTE-EN-ELLA-A-DIARIO.***', 'Eliminar caracteres especiales al inicio y al final.', 'Reemplazar los guiones por espacios.', 'Capitalizar la primera letra.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('   EL-FRACASO-ES-EL-MAESTRO-DEL-xITO-ABRAZALO.***', 'Eliminar espacios al inicio.', 'Reemplazar guiones por espacios.', 'Eliminar caracteres especiales al final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('uNa sOnRiSa Es uN pUeNtE pArA eL cOrAzOn.', 'Normalizar espacios dobles.', 'Corregir la capitalizacin del ttulo.', 'Verificar el punto final.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('&&&dIsFrUtA-dE-cAdA-pAsO-eN-tU-vIdA-Y-aPrEnDe-dE-eLLo.$$$', 'Eliminar caracteres especiales al inicio y al final.', 'Reemplazar los guiones por espacios.', 'Capitalizar la primera letra.');
INSERT INTO estudiante (mensaje, mision_1, mision_2, mision_3) VALUES ('   LA-VIDA-ES-UNA-AVENTURA-ATREVETE-A-EXPLORARLA.***', 'Eliminar espacios al inicio.', 'Reemplazar guiones por espacios.', 'Eliminar caracteres especiales al final.');
-- ...continúa con el resto de los INSERTS del script original...
