import pandas as pd
from decimal import Decimal
def BalanceGeneral():
    print("----- Balance General -----")
    print("--- Activos ---")

    datos_balance = {}

    datos_balance['efectivo'] = float(input("Ingrese el monto de Efectivo: "))
    datos_balance['clientes'] = float(input("Ingrese el monto de Clientes: "))
    datos_balance['DeudoresDiversos'] = float(input("Ingrese el monto de Deudores Diversos: "))
    datos_balance['FuncionariosYEmpleados'] = float(input("Ingrese el monto de Funcionarios y Empleados: "))
    datos_balance['InventarioDeMateriales'] = float(input("Ingrese el monto de Inventario de Materiales: "))
    datos_balance['InventarioDeProductoTerminados'] = float(input("Ingrese el monto de Inventario de Productos Terminados: "))
    datos_balance['Terreno'] = float(input("Ingrese el monto de Terreno: "))
    datos_balance['PlantaYEquipo'] = float(input("Ingrese el monto de Planta y Equipo: "))
    datos_balance['DepreciacionAcumulada'] = float(input("Ingrese el monto de Depreciación Acumulada: "))

    datos_balance['TotalDeActivoCirculante'] = (
        datos_balance['efectivo'] + datos_balance['clientes'] + datos_balance['DeudoresDiversos'] +
        datos_balance['FuncionariosYEmpleados'] + datos_balance['InventarioDeMateriales'] +
        datos_balance['InventarioDeProductoTerminados']
    )
    datos_balance['TotalDeActivoNoCirculante'] = (
        datos_balance['Terreno'] + datos_balance['PlantaYEquipo'] - datos_balance['DepreciacionAcumulada']
    )
    datos_balance['TotalActivo'] = (
        datos_balance['TotalDeActivoCirculante'] + datos_balance['TotalDeActivoNoCirculante']
    )

    print("--- Pasivos ---")
    datos_balance['Proveedores'] = float(input("Ingrese el monto de Proveedores: "))
    datos_balance['DocumentosPorPagar'] = float(input("Ingrese el monto de Documentos por Pagar: "))
    datos_balance['IsrPorPagar'] = float(input("Ingrese el monto de ISR por Pagar: "))
    datos_balance['PrestamosBancarios'] = float(input("Ingrese el monto de Préstamos Bancarios: "))
    datos_balance['CapitalContribuido'] = float(input("Ingrese el monto de Capital Contribuido: "))
    datos_balance['CapitalGanado'] = float(input("Ingrese el monto de Capital Ganado: "))

    datos_balance['TotalDePasivoCortoPlazo'] = (
        datos_balance['Proveedores'] + datos_balance['DocumentosPorPagar'] + datos_balance['IsrPorPagar']
    )
    datos_balance['TotalDePasivoLargoPlazo'] = datos_balance['PrestamosBancarios']
    datos_balance['PasivoTotal'] = (
        datos_balance['TotalDePasivoCortoPlazo'] + datos_balance['TotalDePasivoLargoPlazo']
    )
    datos_balance['CapitalContableTotal'] = (
        datos_balance['CapitalContribuido'] + datos_balance['CapitalGanado']
    )
    datos_balance['TotalPasivo'] = (
        datos_balance['PasivoTotal'] + datos_balance['CapitalContableTotal']
    )

    data = {
        "Categoría": [
            "Efectivo", "Clientes", "Deudores Diversos", "Funcionarios y Empleados",
            "Inventario de Materiales", "Inventario de Productos Terminados", "Terreno",
            "Planta y Equipo", "Depreciación Acumulada", "Total de Activo Circulante",
            "Total de Activo No Circulante", "Total Activo", "Proveedores",
            "Documentos por Pagar", "ISR por Pagar", "Préstamos Bancarios",
            "Capital Contribuido", "Capital Ganado", "Total de Pasivo Corto Plazo",
            "Total de Pasivo Largo Plazo", "Pasivo Total", "Capital Contable Total",
            "Total Pasivo"
        ],
        "Monto": [
            datos_balance['efectivo'], datos_balance['clientes'], datos_balance['DeudoresDiversos'],
            datos_balance['FuncionariosYEmpleados'], datos_balance['InventarioDeMateriales'],
            datos_balance['InventarioDeProductoTerminados'], datos_balance['Terreno'],
            datos_balance['PlantaYEquipo'], datos_balance['DepreciacionAcumulada'],
            datos_balance['TotalDeActivoCirculante'], datos_balance['TotalDeActivoNoCirculante'],
            datos_balance['TotalActivo'], datos_balance['Proveedores'], datos_balance['DocumentosPorPagar'],
            datos_balance['IsrPorPagar'], datos_balance['PrestamosBancarios'],
            datos_balance['CapitalContribuido'], datos_balance['CapitalGanado'],
            datos_balance['TotalDePasivoCortoPlazo'], datos_balance['TotalDePasivoLargoPlazo'],
            datos_balance['PasivoTotal'], datos_balance['CapitalContableTotal'],
            datos_balance['TotalPasivo']
        ]
    }

    df = pd.DataFrame(data)
    print(df)

    if abs(datos_balance['TotalActivo'] - datos_balance['TotalPasivo']) < 0.01:
        print("\nEl Balance General está equilibrado.")
    else:
        diferencia = datos_balance['TotalActivo'] - datos_balance['TotalPasivo']
        print("\nEl Balance General NO está equilibrado. Favor de ingresar los datos correctamente.")
        print(f"\nDiferencia: {diferencia}")

    return datos_balance

def Redaccion():
    print("----- Redacción -----")
    print("\nREQUERIMIENTO DE MATERIALES")

    datos_redaccion = {}

    print("\n----- MA -----")
    datos_redaccion['MAA'] = float(input("Ingrese la Materia Prima A metros: "))
    datos_redaccion['MAB'] = float(input("Ingrese la Materia Prima B metros: "))
    datos_redaccion['MAC'] = float(input("Ingrese la Materia Prima C piezas: "))
    datos_redaccion['MAHR'] = float(input("Ingrese la Mano de Obra Directa horas: "))

    print("\n----- MU -----")
    datos_redaccion['MUA'] = float(input("Ingrese la Materia Prima A metros: "))
    datos_redaccion['MUB'] = float(input("Ingrese la Materia Prima B metros: "))
    datos_redaccion['MUC'] = float(input("Ingrese la Materia Prima C piezas: "))
    datos_redaccion['MUHR'] = float(input("Ingrese la Mano de Obra Directa horas: "))

    print("\n----- MC -----")
    datos_redaccion['MCA'] = float(input("Ingrese la Materia Prima A metros: "))
    datos_redaccion['MCB'] = float(input("Ingrese la Materia Prima B metros: "))
    datos_redaccion['MCC'] = float(input("Ingrese la Materia Prima C piezas: "))
    datos_redaccion['MCHR'] = float(input("Ingrese la Mano de Obra Directa horas: "))

    datos_redaccion['CH1'] = float(input("Ingrese el costo de mano de obra por hora Primer Semestre: "))
    datos_redaccion['CH2'] = float(input("Ingrese el costo de mano de obra por hora Segundo Semestre: "))

    print("\n---- INFORMACION DE INVENTARIOS ----")

    print("\n---- Inventario Inicial Primer Semestre ----")
    datos_redaccion['IIPA'] = float(input("Ingrese la Materia Prima A metros: "))
    datos_redaccion['IIPB'] = float(input("Ingrese la Materia Prima B metros: "))
    datos_redaccion['IIPC'] = float(input("Ingrese la Materia Prima C piezas: "))
    datos_redaccion['IIPMA'] = float(input("Producto MA:"))
    datos_redaccion['IIPMU'] = float(input("Producto MU:"))
    datos_redaccion['IIPMC'] = float(input("Producto MC:"))

    print("\n---- Inventario Final Segundo Semestre ----")
    datos_redaccion['IIFSA'] = float(input("Ingrese la Materia Prima A metros: "))
    datos_redaccion['IIFSB'] = float(input("Ingrese la Materia Prima B metros: "))
    datos_redaccion['IIFSC'] = float(input("Ingrese la Materia Prima C piezas: "))
    datos_redaccion['IIFPMA'] = float(input("Producto MA:"))
    datos_redaccion['IIFPMU'] = float(input("Producto MU:"))
    datos_redaccion['IIFPMC'] = float(input("Producto MC:"))

    print("\n ----- COSTO PRIMER SEMESTRE -----")
    datos_redaccion['CPA'] = float(input("Costo Materia Prima A metros: "))
    datos_redaccion['CPB'] = float(input("Costo Materia Prima B metros: "))
    datos_redaccion['CPC'] = float(input("Costo Materia Prima C piezas: "))

    print("\n ----- COSTO SEGUNDO SEMESTRE -----")
    datos_redaccion['CSA'] = float(input("Costo Materia Prima A metros: "))
    datos_redaccion['CSB'] = float(input("Costo Materia Prima B metros: "))
    datos_redaccion['CSC'] = float(input("Costo Materia Prima C piezas: "))

    print("\n----- PRODUCTOS -----")

    print("\n---- MA ----")
    datos_redaccion['PVPMA'] = float(input("Precio de Venta Primer Semestre MA: "))
    datos_redaccion['PVSMA'] = float(input("Precio de Venta Segundo Semestre MA: "))
    datos_redaccion['VPPMA'] = float(input("Ventas planteadas Primer Semestre MA: "))
    datos_redaccion['VPSMA'] = float(input("Ventas planteadas Segundo Semestre MA: "))

    print("\n---- MU ----")
    datos_redaccion['PVPMU'] = float(input("Precio de Venta Primer Semestre MU: "))
    datos_redaccion['PVSMU'] = float(input("Precio de Venta Segundo Semestre MU: "))
    datos_redaccion['VPPMU'] = float(input("Ventas planteadas Primer Semestre MU: "))
    datos_redaccion['VPSMU'] = float(input("Ventas planteadas Segundo Semestre MU: "))

    print("\n---- MC ----")
    datos_redaccion['PVPMC'] = float(input("Precio de Venta Primer Semestre MC: "))
    datos_redaccion['PVSMC'] = float(input("Precio de Venta Segundo Semestre MC: "))
    datos_redaccion['VPPMC'] = float(input("Ventas planteadas Primer Semestre MC: "))
    datos_redaccion['VPSMC'] = float(input("Ventas planteadas Segundo Semestre MC: "))

    print("\n----- Gastos de Administracion y Ventas -----")
    datos_redaccion['Depreciacion'] = float(input("Depreciación (Anual): "))
    datos_redaccion['SueldosYSalarios'] = float(input("Sueldos y Salarios (Anual): "))
    datos_redaccion['Comisiones'] = float(input("Comisiones: %"))
    datos_redaccion['Varios1'] = float(input("Varios (Primer Semestre): "))
    datos_redaccion['Varios2'] = float(input("Varios (Segundo Semestre): "))
    datos_redaccion['InteresesPorPrestamos'] = float(input("Intereses por Préstamos (Anual): "))

    print("\n----- Gastos de Fabricacion Indirectos -----")
    datos_redaccion['DepreciacionGF'] = float(input("Depreciación (Anual): "))
    datos_redaccion['Seguros'] = float(input("Seguros (Anual): "))
    datos_redaccion['MantenimientoPS'] = float(input("Mantenimiento (Primer Semestre): "))
    datos_redaccion['MantenimientoSS'] = float(input("Mantenimiento (Segundo Semestre): "))
    datos_redaccion['EnergeticosPS'] = float(input("Energéticos (Primer Semestre): "))
    datos_redaccion['EnergeticosSS'] = float(input("Energéticos (Segundo Semestre): "))
    datos_redaccion['VariosGF'] = float(input("Varios (Anual): "))

    datos_redaccion['ISR'] = float(input(f"Ingrese el % de ISR: "))
    datos_redaccion['PTU'] = float(input(f"Ingrese la tasa de % de PTU: "))
    datos_redaccion['Equipo'] = float(input("Si se adquirió equipo nuevo ingrese cantidad, caso contrario ingrese 0: "))

    print("\nDatos ingresados correctamente")

    return datos_redaccion 

def PresupuestoVentas(datos_redaccion):
    """Genera y muestra la tabla de presupuesto de ventas"""
    print("----- Presupuesto de Ventas -----")

    PVPMA = datos_redaccion['PVPMA']
    VPPMA = datos_redaccion['VPPMA']
    PVSMA = datos_redaccion['PVSMA']
    VPSMA = datos_redaccion['VPSMA']

    PVPMU = datos_redaccion['PVPMU']
    VPPMU = datos_redaccion['VPPMU']
    PVSMU = datos_redaccion['PVSMU']
    VPSMU = datos_redaccion['VPSMU']

    PVPMC = datos_redaccion['PVPMC']
    VPPMC = datos_redaccion['VPPMC']
    PVSMC = datos_redaccion['PVSMC']
    VPSMC = datos_redaccion['VPSMC']

    ImporteDeVentaMA1 = VPPMA * PVPMA
    ImporteDeVentaMA2 = VPSMA * PVSMA
    ImporteDeVenta2016 = ImporteDeVentaMA1 + ImporteDeVentaMA2

    ImporteDeVentaMU1 = VPPMU * PVPMU
    ImporteDeVentaMU2 = VPSMU * PVSMU
    ImporteDeVenta20162 = ImporteDeVentaMU1 + ImporteDeVentaMU2

    ImporteDeVentaMC1 = VPPMC * PVPMC
    ImporteDeVentaMC2 = VPSMC * PVSMC
    ImporteDeVenta20163 = ImporteDeVentaMC1 + ImporteDeVentaMC2

    TotalVentasSemestre = ImporteDeVentaMA1 + ImporteDeVentaMU1 + ImporteDeVentaMC1
    TotalVentasSemestre2 = ImporteDeVentaMA2 + ImporteDeVentaMU2 + ImporteDeVentaMC2
    TotalVentas2016 = ImporteDeVenta2016 + ImporteDeVenta20162 + ImporteDeVenta20163

    datos_redaccion['TotalVentasSemestre'] = TotalVentasSemestre
    datos_redaccion['TotalVentasSemestre2'] = TotalVentasSemestre2
    datos_redaccion['TotalVentas2016'] = TotalVentas2016

    df = pd.DataFrame({
        "1er Semestre": [
            "", VPPMA, PVPMA, ImporteDeVentaMA1,
            "", VPPMU, PVPMU, ImporteDeVentaMU1,
            "", VPPMC, PVPMC, ImporteDeVentaMC1,
            TotalVentasSemestre
        ],
        "2do Semestre": [
            "", VPSMA, PVSMA, ImporteDeVentaMA2,
            "", VPSMU, PVSMU, ImporteDeVentaMU2,
            "", VPSMC, PVSMC, ImporteDeVentaMC2,
            TotalVentasSemestre2
        ],
        "2016": [
            "", "", "", ImporteDeVenta2016,
            "", "", "", ImporteDeVenta20162,
            "", "", "", ImporteDeVenta20163,
            TotalVentas2016
        ]
    })

    df.index = [
        "PRODUCTO MA",
        "Unidades a vender",
        "Precio de Venta",
        "Importe de Venta",
        "PRODUCTO MU",
        "Unidades a vender",
        "Precio de Venta",
        "Importe de Venta",
        "PRODUCTO MC",
        "Unidades a vender",
        "Precio de Venta",
        "Importe de Venta",
        "Total de Ventas por Semestre"
    ]

    print("1.- Presupuesto de Ventas\n")
    print(df)
    print("\n")

def DeterminacionSaldoClientesYFlujosEntrada(datos_redaccion, datos_balance):
    print("----- Determinación del Saldo de Clientes y Flujos de Entrada -----")
    clientes = datos_balance['clientes']
    Ventas2016 = datos_redaccion['TotalVentas2016']
    
    TotalClientes2016 = clientes + Ventas2016
    PorCobrar2016 = Ventas2016 * 0.8
    PorCobrar = clientes + PorCobrar2016
    
    datos_redaccion['PorCobrar2016'] = PorCobrar2016

    SaldoClientes = TotalClientes2016 - PorCobrar
    datos_redaccion['SaldoClientes'] = SaldoClientes

    df = pd.DataFrame({
        "Descripcion": [
            "",  
            "",  
            "",  
            "",  
            "",
            "",
            "",
            "",  
            ""
        ],
        "Importe": [
            "",  
            "",  
            "",  
            "",  
            "",  
            clientes,
            PorCobrar2016,
            "",  
            ""   
        ],
        "Total": [
            clientes,
            Ventas2016,
            TotalClientes2016,
            "",  
            "",  
            "",  
            "",  
            PorCobrar,
            SaldoClientes
        ]
    })

    df.index = [
        "Saldo de Clientes 31-Dic-2015",
        "Ventas 2016",
        "Total Clientes 2016",
        "",  
        "Entradas de Efectivo:",
        "Por Cobranza del 2015",
        "Por Cobranza del 2016",
        "",  
        "Saldo de Clientes del 2016"
    ]


    print("2.- Determinación del Saldo de Clientes y Flujos de Entrada\n")
    print(df)
    print("\n")

def PresupuestoProduccion(datos_redaccion):
    #Producto MA
    VPPMA = datos_redaccion['VPPMA']
    VPSMA = datos_redaccion['VPSMA']
    IIPMA = datos_redaccion['IIPMA']
    IIFPMA = datos_redaccion['IIFPMA']

    #Total Unidades a Vender MA    
    UnidadesAVenderMA2016 = VPPMA + VPSMA

    #(=) Total Unidades MA
    TotalUnidadesMA1 = VPPMA + IIPMA
    TotalUnidadesMA2 = VPSMA + IIFPMA
    TotalUnidadesMA2016 = UnidadesAVenderMA2016 + IIFPMA

    #(-) Inventario Inicial MA
    MAInicial = IIPMA

    #(=) Unidades a Producir MA
    UnidadesAproducirMA1 = TotalUnidadesMA1 - MAInicial
    UnidadesAproducirMA2 = TotalUnidadesMA2 - MAInicial
    UnidadesAproducirMA2016 = TotalUnidadesMA2016 - MAInicial

    datos_redaccion['UnidadesAproducirMA1'] = UnidadesAproducirMA1
    datos_redaccion['UnidadesAproducirMA2'] = UnidadesAproducirMA2
    datos_redaccion['UnidadesAproducirMA2016'] = UnidadesAproducirMA2016

    #Producto MU
    VPPMU = datos_redaccion['VPPMU']
    VPSMU = datos_redaccion['VPSMU']
    IIPMU = datos_redaccion['IIPMU']
    IIFPMU = datos_redaccion['IIFPMU']

    #Total Unidades a Vender MU    
    UnidadesAVenderMU2016 = VPPMU + VPSMU

    #(=) Total Unidades MU
    TotalUnidadesMU1 = VPPMU + IIPMU
    TotalUnidadesMU2 = VPSMU + IIFPMU
    TotalUnidadesMU2016 = UnidadesAVenderMU2016 + IIFPMU

    #(-) Inventario Inicial MU
    MUInicial = IIPMU

    #(=) Unidades a Producir MU
    UnidadesAproducirMU1 = TotalUnidadesMU1 - MUInicial
    UnidadesAproducirMU2 = TotalUnidadesMU2 - MUInicial
    UnidadesAproducirMU2016 = TotalUnidadesMU2016 - MUInicial

    datos_redaccion['UnidadesAproducirMU1'] = UnidadesAproducirMU1
    datos_redaccion['UnidadesAproducirMU2'] = UnidadesAproducirMU2
    datos_redaccion['UnidadesAproducirMU2016'] = UnidadesAproducirMU2016

    #Producto MC
    VPPMC = datos_redaccion['VPPMC']
    VPSMC = datos_redaccion['VPSMC']
    IIPMC = datos_redaccion['IIPMC']
    IIFPMC = datos_redaccion['IIFPMC']

    #Total Unidades a Vender MC
    UnidadesAVenderMC2016 = VPPMC + VPSMC

    #(=) Total Unidades MC
    TotalUnidadesMC1 = VPPMC + IIPMC
    TotalUnidadesMC2 = VPSMC + IIFPMC
    TotalUnidadesMC2016 = UnidadesAVenderMC2016 + IIFPMC

    #(-) Inventario Inicial MC
    MCInicial = IIPMC

    #(=) Unidades a Producir MC
    UnidadesAproducirMC1 = TotalUnidadesMC1 - MCInicial
    UnidadesAproducirMC2 = TotalUnidadesMC2 - MCInicial
    UnidadesAproducirMC2016 = TotalUnidadesMC2016 - MCInicial

    datos_redaccion['UnidadesAproducirMC1'] = UnidadesAproducirMC1
    datos_redaccion['UnidadesAproducirMC2'] = UnidadesAproducirMC2
    datos_redaccion['UnidadesAproducirMC2016'] = UnidadesAproducirMC2016

    df = pd.DataFrame({

        "Descripcion": [
            "Producto MA",
            "Unidades a Vender",
            "(+) Inventario Final",
            "(=) Total de Unidades",
            "(-) Inventario Inicial",
            "(=) Unidades a Producir",
            "",
            "Producto MU",
            "Unidades a Vender",
            "(+) Inventario Final",
            "(=) Total de Unidades",
            "(-) Inventario Inicial",
            "(=) Unidades a Producir",
            "",
            "Producto MC",
            "Unidades a Vender",
            "(+) Inventario Final",
            "(=) Total de Unidades",
            "(-) Inventario Inicial",
            "(=) Unidades a Producir",
            ""
        ],

        "1er Semestre": [
            "",
            VPPMA,
            IIPMA,
            TotalUnidadesMA1,
            MAInicial,
            UnidadesAproducirMA1,
            "",
            "",
            VPPMU,
            IIPMU,
            TotalUnidadesMU1,
            MUInicial,
            UnidadesAproducirMU1,
            "",
            "",
            VPPMC,
            IIPMC,
            TotalUnidadesMC1,
            MCInicial,
            UnidadesAproducirMC1,
            ""

        ],

        "2do Semestre": [
            "",
            VPSMA,
            IIFPMA,
            TotalUnidadesMA2,
            MAInicial,
            UnidadesAproducirMA2,
            " ",
            " ",
            VPSMU,
            IIFPMU,
            TotalUnidadesMU2,
            MUInicial,
            UnidadesAproducirMU2,
            "",
            " ",
            VPSMC,
            IIFPMC,
            TotalUnidadesMC2,
            MCInicial,
            UnidadesAproducirMC2,
            ""

        ],

        "Total 2016": [
            "",
            UnidadesAVenderMA2016,
            IIFPMA,
            TotalUnidadesMA2016,
            MAInicial,
            UnidadesAproducirMA2016,
            "",
            "",
            UnidadesAVenderMU2016,
            IIFPMA,
            TotalUnidadesMU2016,
            MAInicial,
            UnidadesAproducirMU2016,
            "",
            "",
            UnidadesAVenderMC2016,
            IIFPMC,
            TotalUnidadesMC2016,
            MCInicial,
            UnidadesAproducirMC2016,
            ""
        ]
    })
    print("3.- Presupuesto de Produccion")
    print(df)
    print("\n")

def PresupuestoRequerimientoMateriales(datos_redaccion):

    #Producto MA
    UnidadesAproducirMA1 = datos_redaccion['UnidadesAproducirMA1']
    UnidadesAproducirMA2 = datos_redaccion['UnidadesAproducirMA2']
    UnidadesAproducirMA2016 = datos_redaccion['UnidadesAproducirMA2016'] 

    MAA = datos_redaccion['MAA']
    MAB = datos_redaccion['MAB']
    MAC = datos_redaccion['MAC']

    #Total de Material A requerido
    TMAA1 = MAA * UnidadesAproducirMA1
    TMAA2 = MAA * UnidadesAproducirMA2
    TMAAT = MAA * UnidadesAproducirMA2016

    #Total de Material B requerido
    TMAB1 = MAB * UnidadesAproducirMA1
    TMAB2 = MAB * UnidadesAproducirMA2
    TMABT = MAB * UnidadesAproducirMA2016

    #Total de Material C requerido 
    TMAC1 = MAC * UnidadesAproducirMA1
    TMAC2 = MAC * UnidadesAproducirMA2
    TMACT = MAC * UnidadesAproducirMA2016

    #Producto MU
    UnidadesAproducirMU1 = datos_redaccion['UnidadesAproducirMU1']
    UnidadesAproducirMU2 = datos_redaccion['UnidadesAproducirMU2']
    UnidadesAproducirMU2016 = datos_redaccion['UnidadesAproducirMU2016'] 

    MUA = datos_redaccion['MUA']
    MUB = datos_redaccion['MUB']
    MUC = datos_redaccion['MUC']

    #Total de Material A requerido
    TMUA1 = MUA * UnidadesAproducirMU1
    TMUA2 = MUA * UnidadesAproducirMU2
    TMUAT = MUA * UnidadesAproducirMU2016

    #Total de Material B requerido
    TMUB1 = MUB * UnidadesAproducirMU1
    TMUB2 = MUB * UnidadesAproducirMU2
    TMUBT = MUB * UnidadesAproducirMU2016

    #Total de Material C requerido 
    TMUC1 = MUC * UnidadesAproducirMU1
    TMUC2 = MUC * UnidadesAproducirMU2
    TMUCT = MUC * UnidadesAproducirMU2016

    #Producto MC
    UnidadesAproducirMC1 = datos_redaccion['UnidadesAproducirMC1']
    UnidadesAproducirMC2 = datos_redaccion['UnidadesAproducirMC2']
    UnidadesAproducirMC2016 = datos_redaccion['UnidadesAproducirMC2016'] 

    MCA = datos_redaccion['MCA']
    MCB = datos_redaccion['MCB']
    MCC = datos_redaccion['MCC']

    #Total de Material A requerido
    TMCA1 = MCA * UnidadesAproducirMC1
    TMCA2 = MCA * UnidadesAproducirMC2
    TMCAT = MCA * UnidadesAproducirMC2016

    #Total de Material B requerido
    TMCB1 = MCB * UnidadesAproducirMC1
    TMCB2 = MCB * UnidadesAproducirMC2
    TMCBT = MCB * UnidadesAproducirMC2016

    #Total de Material C requerido 
    TMCC1 = MCC * UnidadesAproducirMC1
    TMCC2 = MCC * UnidadesAproducirMC2
    TMCCT = MCC * UnidadesAproducirMC2016

    df = pd.DataFrame({
        "Descripcion": [
            "Producto MA",
            "Unidades a Producir",
            "",
            "Material A",
            "Requerimiento de Material",
            "Total de Material A requerido",
            "Material B",
            "Requerimiento de material",
            "Total de Material B requerido",
            "Material C",
            "Requerimiento de material",
            "Total de Material C requerido",
            "",
            "Producto MU",
            "Unidades a Producir",
            "",
            "Material A",
            "Requerimiento de Material",
            "Total de Material A requerido",
            "Material B",
            "Requerimiento de material",
            "Total de Material B requerido",
            "Material C",
            "Requerimiento de material",
            "Total de Material C requerido",
            "",
            "Producto MC",
            "Unidades a Producir",
            "",
            "Material A",
            "Requerimiento de Material",
            "Total de Material A requerido",
            "Material B",
            "Requerimiento de material",
            "Total de Material B requerido",
            "Material C",
            "Requerimiento de material",
            "Total de Material C requerido"

        ],
        "1er Semestre":[
            "",
            UnidadesAproducirMA1,
            "",
            "",
            MAA,
            TMAA1,
            "",
            MAB,
            TMAB1,
            "",
            MAC,
            TMAC1,
            "",
            "",
            UnidadesAproducirMU1,
            "",
            "",
            MUA,
            TMUA1,
            "",
            MUB,
            TMUB1,
            "",
            MUC,
            TMUC1,
            "",
            "",
            UnidadesAproducirMC1,
            "",
            "",
            MCA,
            TMCA1,
            "",
            MCB,
            TMCB1,
            "",
            MCC,
            TMCC1

        ],
        "2do. Semestre":[
            "",
            UnidadesAproducirMA2,
            "",
            "",
            MAA,
            TMAA2,
            "",
            MAB,
            TMAB2,
            "",
            MAC,
            TMAC2,
            "",
            "",
            UnidadesAproducirMU2,
            "",
            "",
            MUA,
            TMUA2,
            "",
            MUB,
            TMUB2,
            "",
            MUC,
            TMUC2,
            "",
            "",
            UnidadesAproducirMC2,
            "",
            "",
            MCA,
            TMCA2,
            "",
            MCB,
            TMCB2,
            "",
            MCC,
            TMCC2

        ],
        "Total 2016":[
            "",
            UnidadesAproducirMA2016,
            "",
            "",
            MAA,
            TMAAT,
            "",
            MAB,
            TMABT,
            "",
            MAC,
            TMACT,
            "",
            "",
            UnidadesAproducirMU2016,
            "",
            "",
            MUA,
            TMUAT,
            "",
            MUB,
            TMUBT,
            "",
            MUC,
            TMUCT,
            "",
            "",
            UnidadesAproducirMC2016,
            "",
            "",
            MCA,
            TMCAT,
            "",
            MCB,
            TMCBT,
            "",
            MCC,
            TMCC1
        ]
    })

    #Material A
    MaterialA1 = TMAA1 + TMUA1 + TMCA1
    MaterialA2 = TMAA2 + TMUA2 + TMCA2
    MaterialAT = TMAAT + TMUAT + TMCAT

    datos_redaccion['MaterialA1'] = MaterialA1
    datos_redaccion['MaterialA2'] = MaterialA2
    datos_redaccion['MaterialAT'] = MaterialAT

    #Material B
    MaterialB1 = TMAB1 + TMUB1 + TMCB1
    MaterialB2 = TMAB2 + TMUB2 + TMCB2
    MaterialBT = TMABT + TMUBT + TMCBT

    datos_redaccion['MaterialB1'] = MaterialB1
    datos_redaccion['MaterialB2'] = MaterialB2
    datos_redaccion['MaterialBT'] = MaterialBT


    #Material C
    MaterialC1 = TMAC1 + TMUC1 + TMCC1
    MaterialC2 = TMAC2 + TMUC2 + TMCC2
    MaterialCT = TMACT + TMUCT + TMCCT

    datos_redaccion['MaterialC1'] = MaterialC1
    datos_redaccion['MaterialC2'] = MaterialC2
    datos_redaccion['MaterialCT'] = MaterialCT

    
    df2 = pd.DataFrame({
        "Total de Requerimientos":[
            "Material A",
            "Material B",
            "Material C"

        ],
        "1ro":[
            MaterialA1,
            MaterialB1,
            MaterialC1
            

        ],
        "2ndo":[
            MaterialA2,
            MaterialB2,
            MaterialC2
        ],
        "Total":[
            MaterialAT,
            MaterialBT,
            MaterialCT
        ]

    })
    

    print("4.- Presupuesto de Requerimiento de Materiales")
    print(df)
    print("\n") 
    print(df2)
    print("\n")  

def PresupuestoCompraMateriales(datos_redaccion):
    """Funcion de Presupuesto de Compra de Materiales"""

    #Material A
    MaterialA1 = datos_redaccion['MaterialA1']
    MaterialA2 = datos_redaccion['MaterialA2']
    MaterialAT = datos_redaccion['MaterialAT']
    IIPA = datos_redaccion['IIPA']
    IIFSA = datos_redaccion['IIFSA']
    TotalMaterialesA1 = MaterialA1 + IIPA
    TotalMaterialesA2 = MaterialA2 + IIFSA
    TotalMaterialesAT = MaterialAT + IIFSA
    MaterialAComprarA1 = TotalMaterialesA1 - IIPA
    MaterialAComprarA2 = TotalMaterialesA2 - IIPA
    MaterialAComprarAT = TotalMaterialesAT - IIPA
    CPA = datos_redaccion['CPA']
    CSA = datos_redaccion['CSA']
    TotalMaterialA1S = MaterialAComprarA1 * CPA
    TotalMaterialA2S = MaterialAComprarA2 * CSA
    TotalMaterialA = TotalMaterialA1S + TotalMaterialA2S

    #Material B
    MaterialB1 = datos_redaccion['MaterialB1']
    MaterialB2 = datos_redaccion['MaterialB2']
    MaterialBT = datos_redaccion['MaterialBT']
    IIPB = datos_redaccion['IIPB']
    IIFSB = datos_redaccion['IIFSB']
    TotalMaterialesB1 = MaterialB1 + IIPB
    TotalMaterialesB2 = MaterialB2 + IIFSB
    TotalMaterialesBT = MaterialBT + IIFSB
    MaterialAComprarB1 = TotalMaterialesB1 - IIPB
    MaterialAComprarB2 = TotalMaterialesB2 - IIPB
    MaterialAComprarBT = TotalMaterialesBT - IIPB
    CPB = datos_redaccion['CPB']
    CSB = datos_redaccion['CSB']
    TotalMaterialB1S = MaterialAComprarB1 * CPB
    TotalMaterialB2S = MaterialAComprarB2 * CSB
    TotalMaterialB = TotalMaterialB1S + TotalMaterialB2S

    #Material C
    MaterialC1 = datos_redaccion['MaterialC1']
    MaterialC2 = datos_redaccion['MaterialC2']
    MaterialCT = datos_redaccion['MaterialCT']
    IIPC = datos_redaccion['IIPC']
    IIFSC = datos_redaccion['IIFSC']
    TotalMaterialesC1 = MaterialC1 + IIPC
    TotalMaterialesC2 = MaterialC2 + IIFSC
    TotalMaterialesCT = MaterialCT + IIFSC
    MaterialAComprarC1 = TotalMaterialesC1 - IIPC
    MaterialAComprarC2 = TotalMaterialesC2 - IIPC
    MaterialAComprarCT = TotalMaterialesCT - IIPC
    CPC = datos_redaccion['CPC']
    CSC = datos_redaccion['CSC']
    TotalMaterialC1S = MaterialAComprarC1 * CPC
    TotalMaterialC2S = MaterialAComprarC2 * CSC
    TotalMaterialC = TotalMaterialC1S + TotalMaterialC2S

    ComprasTotales1 = TotalMaterialA1S + TotalMaterialB1S + TotalMaterialC1S
    ComprasTotales2 = TotalMaterialA2S + TotalMaterialB2S + TotalMaterialC2S
    ComprasTotalesT = TotalMaterialA + TotalMaterialB + TotalMaterialC

    datos_redaccion['ComprasTotalesT'] = ComprasTotalesT

    df = pd.DataFrame({
        "Descripcion":[
            "Material A",
            "Requerimiento de materiales",
            "(+)Inventario Final",
            "Total de Materiales",
            "(-) Inventario Inicial",
            "Material a comprar",
            "Precio de Compra",
            "Total de Material A en $:",
            "",
            "Material B",
            "Requerimiento de materiales",
            "(+)Inventario Final",
            "Total de Materiales",
            "(-) Inventario Inicial",
            "Material a comprar",
            "Precio de Compra",
            "Total de Material A en $:",
            "",
            "Material C",
            "Requerimiento de materiales",
            "(+)Inventario Final",
            "Total de Materiales",
            "(-) Inventario Inicial",
            "Material a comprar",
            "Precio de Compra",
            "Total de Material A en $:",
            "",
            "Compras totales:"
        ],
        "1er Semestre":[
            "",
            MaterialA1,
            IIPA,
            TotalMaterialesA1,
            IIPA,
            MaterialAComprarA1,
            CPA,
            TotalMaterialA1S,
            "",
            "",
            MaterialB1,
            IIPB,
            TotalMaterialesB1,
            IIPB,
            MaterialAComprarB1,
            CPB,
            TotalMaterialB1S,
            "",
            "",
            MaterialC1,
            IIPC,
            TotalMaterialesC1,
            IIPC,
            MaterialAComprarC1,
            CPC,
            TotalMaterialC1S,
            "",
            ComprasTotales1

        ],
        "2do Semestre":[
            "",
            MaterialA2,
            IIFSA,
            TotalMaterialesA2,
            IIPA,
            MaterialAComprarA2,
            CSA,
            TotalMaterialA2S,
            "",
            "",
            MaterialB2,
            IIFSB,
            TotalMaterialesB2,
            IIPB,
            MaterialAComprarB2,
            CSB,
            TotalMaterialB2S,
            "",
            "",
            MaterialC2,
            IIFSC,
            TotalMaterialesC2,
            IIPC,
            MaterialAComprarC2,
            CSC,
            TotalMaterialC2S,
            "",
            ComprasTotales2

        ],
        "Total 2016":[
            "",
            MaterialAT,
            IIFSA,
            TotalMaterialesAT,
            IIPA,
            MaterialAComprarAT,
            "",
            TotalMaterialA,
            "",
            "",
            MaterialBT,
            IIFSB,
            TotalMaterialesBT,
            IIPB,
            MaterialAComprarBT,
            "",
            TotalMaterialB,
            "",
            "",
            MaterialCT,
            IIFSC,
            TotalMaterialesCT,
            IIPC,
            MaterialAComprarCT,
            "",
            TotalMaterialC,
            "",
            ComprasTotalesT

        ]
    })

    print("5.- Presupuesto de Compra de Materiales")
    print(df)
    print("\n")

def DeterminacionSaldoProveedores(datos_balance, datos_redaccion):
    proveedores = datos_balance['Proveedores']
    ComprasTotalesT = datos_redaccion['ComprasTotalesT']
    TotalProveedores = proveedores + ComprasTotalesT
    PorProveedores2016 = ComprasTotalesT *.5
    TotalSalidas = proveedores + PorProveedores2016
    SaldoProveedores = TotalProveedores - TotalSalidas

    datos_redaccion['SaldoProveedores'] = SaldoProveedores
    datos_redaccion['PorProveedores2016'] = PorProveedores2016
    datos_redaccion['proveedores2015'] = proveedores

    df = pd.DataFrame({
        "Descripcion":[
            "Saldo de Proveedores 31-12-2015",
            "Compras 2016",
            "Total de Proveedores",
            "",
            "Salidas de Efectivo",
            "Por Proveedores del 2015",
            "Por Proveedores del 2016",
            "Total de Salidas 2016:",
            "",
            "Saldo de Proveedores del 2016"
        ],
        "Importe":[
            "",
            "",
            "",
            "",
            "",
            proveedores,
            PorProveedores2016,
            "",
            "",
            ""
        ],
        "Total":[
            proveedores,
            ComprasTotalesT,
            TotalProveedores,
            "",
            "",
            "",
            "",
            TotalSalidas,
            "",
            SaldoProveedores
        ]
    })

    print("6.- Determinacion del saldo de Proveedores y Flujo de Salidas")
    print(df)
    print("\n")

def PresupuestoManoObraDirecta(datos_redaccion):
    CH1 = datos_redaccion['CH1']
    CH2 = datos_redaccion['CH2']

    #Producto MA
    UnidadesAproducirMA1 = datos_redaccion['UnidadesAproducirMA1']
    UnidadesAproducirMA2 = datos_redaccion['UnidadesAproducirMA2']
    UnidadesAproducirMA2016 = datos_redaccion['UnidadesAproducirMA2016']
    MAHR = datos_redaccion['MAHR']    
    THRMA1 = UnidadesAproducirMA1 * MAHR
    THRMA2 = UnidadesAproducirMA2 * MAHR
    THRMAT = UnidadesAproducirMA2016 * MAHR
    IMODMA1 = THRMA1 * CH1
    IMODMA2 = THRMA2 * CH2
    IMODMAT = IMODMA1 + IMODMA2

    #Producto MU
    UnidadesAproducirMU1 = datos_redaccion['UnidadesAproducirMU1']
    UnidadesAproducirMU2 = datos_redaccion['UnidadesAproducirMU2']
    UnidadesAproducirMU2016 = datos_redaccion['UnidadesAproducirMU2016']
    MUHR = datos_redaccion['MUHR']    
    THRMU1 = UnidadesAproducirMU1 * MUHR
    THRMU2 = UnidadesAproducirMU2 * MUHR
    THRMUT = UnidadesAproducirMU2016 * MUHR
    IMODMU1 = THRMU1 * CH1
    IMODMU2 = THRMU2 * CH2
    IMODMUT = IMODMU1 + IMODMU2

    #Producto MC
    UnidadesAproducirMC1 = datos_redaccion['UnidadesAproducirMC1']
    UnidadesAproducirMC2 = datos_redaccion['UnidadesAproducirMC2']
    UnidadesAproducirMC2016 = datos_redaccion['UnidadesAproducirMC2016']
    MCHR = datos_redaccion['MCHR']    
    THRMC1 = UnidadesAproducirMC1 * MCHR
    THRMC2 = UnidadesAproducirMC2 * MCHR
    THRMCT = UnidadesAproducirMC2016 * MCHR
    IMODMC1 = THRMC1 * CH1
    IMODMC2 = THRMC2 * CH2
    IMODMCT = IMODMC1 + IMODMC2

    #Total de horas requeridas por semestre
    THR1 = THRMA1 + THRMU1 + THRMC1
    THR2 = THRMA2 + THRMU2 + THRMC2
    THRT = THRMAT + THRMUT + THRMCT

    datos_redaccion['THRT'] = THRT

    #Total de MOD por semestre
    TMOD1 = IMODMA1 + IMODMU1 + IMODMC1
    TMOD2 = IMODMA2 + IMODMU2 + IMODMC2
    TMODT = IMODMAT + IMODMUT + IMODMCT
    datos_redaccion['TMODT'] = TMODT

    df = pd.DataFrame({
        "Descripcion":[
            "Producto MA",
            "Unidades a producir",
            "Horas requeridas por unidad",
            "Total de horas requeridas",
            "Cuota por hora",
            "Importe de M.O.D.",
            "",
            "Producto MU",
            "Unidades a producir",
            "Horas requeridas por unidad",
            "Total de horas requeridas",
            "Cuota por hora",
            "Importe de M.O.D.",
            "",
            "Producto MC",
            "Unidades a producir",
            "Horas requeridas por unidad",
            "Total de horas requeridas",
            "Cuota por hora",
            "Importe de M.O.D.",
            "",
            "Total de hr requeridas por semestre",
            "Total de M.O.D. por semestre"
        ],
        "1er Semestre": [
            "",
            UnidadesAproducirMA1,
            MAHR,
            THRMA1,
            CH1,
            IMODMA1,
            "",
            "",
            UnidadesAproducirMU1,
            MUHR,
            THRMU1,
            CH1,
            IMODMU1,
            "",
            "",
            UnidadesAproducirMC1,
            MCHR,
            THRMC1,
            CH1,
            IMODMC1,
            "",
            THR1,
            TMOD1
        ],
        "2do Semestre":[
            "",
            UnidadesAproducirMA2,
            MAHR,
            THRMA2,
            CH2,
            IMODMA2,
            "",
            "",
            UnidadesAproducirMU2,
            MUHR,
            THRMU2,
            CH2,
            IMODMU2,
            "",
            "",
            UnidadesAproducirMC2,
            MCHR,
            THRMC2,
            CH2,
            IMODMC2,
            "",
            THR2,
            TMOD2
        ],
        "Total 2016":[ 
            "",
            UnidadesAproducirMA2016,
            MAHR,
            THRMAT,
            "",
            IMODMAT,
            "",
            "",
            UnidadesAproducirMU2016,
            MUHR,
            THRMUT,
            "",
            IMODMUT,
            "",
            "",
            UnidadesAproducirMC2016,
            MCHR,
            THRMCT,
            "",
            IMODMCT,
            "",
            THRT,
            TMODT
        ]
    })
    print("7.- Presupuesto de Mano de Obra Directa")
    print(df)
    print("\n")

def PresupuestoGastosIndirectos(datos_redaccion):
    THRT = datos_redaccion['THRT']
    DepreciacionGF = datos_redaccion['DepreciacionGF'] / 2
    Seguros = datos_redaccion['Seguros'] / 2
    MantenimientoPS = datos_redaccion['MantenimientoPS']
    MantenimientoSS = datos_redaccion['MantenimientoSS']
    EnergeticosPS = datos_redaccion['EnergeticosPS']
    EnergeticosSS = datos_redaccion['EnergeticosSS']
    VariosGF = datos_redaccion['VariosGF'] / 2
    TDepreciacion = DepreciacionGF + DepreciacionGF
    TSeguros = Seguros + Seguros
    TMantenimiento = MantenimientoPS + MantenimientoSS
    TEnergeticos = EnergeticosPS + EnergeticosSS
    TVarios = VariosGF + VariosGF
    TGIF1 = DepreciacionGF + Seguros + MantenimientoPS + EnergeticosPS + VariosGF
    TGIF2 = DepreciacionGF + Seguros + MantenimientoSS + EnergeticosSS + VariosGF
    TGIFT = TDepreciacion + TSeguros + TMantenimiento + TEnergeticos + TVarios
    CHRGIF = TGIFT / THRT
    datos_redaccion['CHRGIF'] = CHRGIF
    datos_redaccion['TGIFT'] = TGIFT
    datos_redaccion['PagoGastosIndirectosFabricacion'] = TGIFT - TDepreciacion
    datos_redaccion['TDepreciacion1'] = TDepreciacion

    df = pd.DataFrame({
        "Descripcion":[ 
             "Depreciacion",
             "Seguros",
             "Mantenimiento",
             "Energeticos",
             "Varios",
             "Total G.I.F. por semestre"
        ],
        "1er Semestre":[ 
            DepreciacionGF,
            Seguros,
            MantenimientoPS,
            EnergeticosPS,
            VariosGF,
            TGIF1
        ],
        "2do Semestre":[ 
            DepreciacionGF,
            Seguros,
            MantenimientoSS,
            EnergeticosSS,
            VariosGF,
            TGIF2
        ],
        "Total 2016":[ 
            TDepreciacion,
            TSeguros,
            TMantenimiento,
            TEnergeticos,
            TVarios,
            TGIFT
        ]
    })
    df2 = pd.DataFrame({
        "Concepto":[ 
            "Total G.I.F.",
            "(/)Total horas M.O.D. Anual",
            "(=)Costo por Hora de G.I.F."
        ],
        "Monto":[ 
            TGIFT,
            THRT,
            CHRGIF
        ]
    })
    print("8.- Presupuesto de Gastos Indirectos de Fabricacion")
    print(df)
    print(df2)
    print("\n")

def PresupuestoGastosOperacion(datos_redaccion):
    TotalVentasSemestre = datos_redaccion['TotalVentasSemestre']
    TotalVentasSemestre2 = datos_redaccion['TotalVentasSemestre2']
    Depreciacion = datos_redaccion['Depreciacion'] / 2
    TDepreciacion = Depreciacion + Depreciacion
    Sueldos = datos_redaccion['SueldosYSalarios'] / 2
    TSueldos = Sueldos + Sueldos
    ComisionPorcentaje = datos_redaccion['Comisiones']
    Comisiones = TotalVentasSemestre * (ComisionPorcentaje / 100)
    Comisiones2 = TotalVentasSemestre2 * (ComisionPorcentaje / 100)
    TComisiones = Comisiones + Comisiones2
    Varios = datos_redaccion['Varios1']
    Varios2 = datos_redaccion['Varios2']
    TVarios = Varios + Varios2
    Intereses = datos_redaccion['InteresesPorPrestamos'] / 2
    TIntereses = Intereses + Intereses
    TGO1 = Depreciacion + Sueldos + Comisiones + Varios + Intereses
    TGO2 = Depreciacion + Sueldos + Comisiones2 + Varios2 + Intereses
    TGOT = TDepreciacion + TSueldos + TComisiones + TVarios + TIntereses
    datos_redaccion['TGOT'] = TGOT
    datos_redaccion['PagoGastosOperacion'] = TGOT - TDepreciacion
    datos_redaccion['TDepreciacion2'] = TDepreciacion
    
    df = pd.DataFrame({
        "Descripcion":[
            "Depreciacion",
            "Sueldos y Salarios",
            "Comisiones",
            "Varios",
            "Intereses del Prestamo",
            "Total de Gastos de Operacion"

        ],
        "1er Semestre":[ 
            Depreciacion,
            Sueldos,
            Comisiones,
            Varios,
            Intereses,
            TGO1

        ],
        "2do Semestre":[
            Depreciacion, 
            Sueldos,
            Comisiones2,
            Varios2,
            Intereses,
            TGO2
             
        ],
        "Total 2016":[ 
            TDepreciacion,
            TSueldos,
            TComisiones,
            TVarios,
            TIntereses,
            TGOT
        ]
    })
    print("9.- Presupuesto de Gastos de Operacion")
    print(df)
    print("\n")

def DeterminacionCostoUnitarioProductosTerminados(datos_redaccion):
    #Producto MA
    CH1 = datos_redaccion['CH1']
    CH2 = datos_redaccion['CH2']
    CSA = datos_redaccion['CSA'] #Costo A 
    CSB = datos_redaccion['CSB'] #Costo B
    CSC = datos_redaccion['CSC'] #Costo C
    GIF = datos_redaccion['CHRGIF']
    MAA = datos_redaccion['MAA'] #Requerimiento Materiales
    MAB = datos_redaccion['MAB']
    MAC = datos_redaccion['MAC']
    MAHR = datos_redaccion['MAHR']
    TMAA = CSA * MAA
    TMAB = CSB * MAB
    TMAC = CSC * MAC
    TMOA = CH2 * MAHR
    TGIFA = GIF * MAHR
    CUA = TMAA + TMAB + TMAC + TMOA + TGIFA
    datos_redaccion['CUA'] = CUA

    #Producto MU
    MUA = datos_redaccion['MUA']
    MUB = datos_redaccion['MUB']
    MUC = datos_redaccion['MUC']
    MUHR = datos_redaccion['MUHR']
    TMUA = CSA * MUA
    TMUB = CSB * MUB
    TMUC = CSC * MUC
    TMOU = CH2 * MUHR
    TGIFU = GIF * MUHR
    CUB = TMUA + TMUB + TMUC + TMOU + TGIFU
    datos_redaccion['CUB'] = CUB

    #Producto MC
    MCA = datos_redaccion['MCA']
    MCB = datos_redaccion['MCB']
    MCC = datos_redaccion['MCC']
    MCHR = datos_redaccion['MCHR']
    TMCA = CSA * MCA
    TMCB = CSB * MCB
    TMCC = CSC * MCC
    TMOC = CH2 * MCHR
    TGIFC = GIF * MCHR
    CUC = TMCA + TMCB + TMCC + TMOC + TGIFC
    datos_redaccion['CUC'] = CUC

    df = pd.DataFrame({
        "Descripcion":[
            "Material A",
            "Material B",
            "Material C",
            "Mano de Obra",
            "Gastos Indirectos de Fabricacion", 
            "Costo Unitario"

        ],
        "Costo":[
            CSA,
            CSB,
            CSC, 
            CH2,
            GIF,
            ""

        ],  
        "Cantidad":[
            MAA,
            MAB, 
            MAC,
            MAHR,
            MAHR,
            ""

        ],
        "Costo Unitario":[
            TMAA,
            TMAB,
            TMAC,
            TMOA,
            TGIFA,
            CUA

        ]
    })

    df2 = pd.DataFrame({
        "Descripcion":[
            "Material A",
            "Material B",
            "Material C",
            "Mano de Obra",
            "Gastos Indirectos de Fabricacion", 
            "Costo Unitario"

        ],
        "Costo":[
            CSA,
            CSB,
            CSC, 
            CH2,
            GIF,
            ""

        ],  
        "Cantidad":[
            MUA,
            MUB, 
            MUC,
            MUHR,
            MUHR,
            ""

        ],
        "Costo Unitario":[
            TMUA,
            TMUB,
            TMUC,
            TMOU,
            TGIFU,
            CUB

        ]
    })

    df3 = pd.DataFrame({
        "Descripcion":[
            "Material A",
            "Material B",
            "Material C",
            "Mano de Obra",
            "Gastos Indirectos de Fabricacion", 
            "Costo Unitario"

        ],
        "Costo":[
            CSA,
            CSB,
            CSC, 
            CH2,
            GIF,
            ""

        ],  
        "Cantidad":[
            MCA,
            MCB, 
            MCC,
            MCHR,
            MCHR,
            ""

        ],
        "Costo Unitario":[
            TMCA,
            TMCB,
            TMCC,
            TMOC,
            TGIFC,
            CUC

        ]
    })


    print("10.- Determinacion del Costo Unitario de Productos Terminados")
    print("------ Producto MA ------")
    print(df)
    print("\n------ PRODUCTO MU ------")
    print(df2)
    print("\n------ PRODUCTO MC ------")
    print(df3)

def ValuacionInventariosFinales(datos_redaccion):
    IIFSA = datos_redaccion['IIFSA']
    IIFSB = datos_redaccion['IIFSB']
    IIFSC = datos_redaccion['IIFSC']
    CSA = datos_redaccion['CSA'] #Costo A 
    CSB = datos_redaccion['CSB'] #Costo B
    CSC = datos_redaccion['CSC'] #Costo C
    TCMAA = IIFSA * CSA
    TCMAB = IIFSB * CSB
    TCMAC = IIFSC * CSC
    TIFM = TCMAA + TCMAB + TCMAC #Inventario Final de Materiales
    datos_redaccion['TIFM'] = TIFM

    df = pd.DataFrame({
        "Descripcion":[ 
            "Material A",
            "Material B",
            "Material C",
            "Inventario Final de Materiales"

        ],
        "Unidades":[ 
            IIFSA,
            IIFSB,
            IIFSC,
            ""

        ],
        "Costo Unitario":[ 
            CSA,
            CSB,
            CSC,
            ""

        ],
        "Costo Total":[ 
            TCMAA,
            TCMAB,
            TCMAC,
            TIFM
        ]
    })

    IIFPMA = datos_redaccion['IIFPMA']
    IIFPMU = datos_redaccion['IIFPMU']
    IIFPMC = datos_redaccion['IIFPMC']
    CUA = datos_redaccion['CUA'] 
    CUB = datos_redaccion['CUB'] 
    CUC = datos_redaccion['CUC']
    TCTMA = IIFPMA * CUA
    TCTMU = IIFPMU * CUB
    TCTMC = IIFPMC * CUC 
    TIFP = TCTMA + TCTMU + TCTMC
    datos_redaccion['TIFP'] = TIFP

    df2 = pd.DataFrame({
        "Descripcion":[ 
            "Producto MA",
            "Producto MU",
            "Producto MC",
            "Inventario Final de Producto Terminado"

        ],
        "Unidades":[
            IIFPMA, 
            IIFPMU,
            IIFPMC,
            ""

        ],
        "Costo Unitario":[
            CUA, 
            CUB,
            CUC,
            ""

        ],
        "Costo Total":[
            TCTMA,
            TCTMU,
            TCTMC,
            TIFP 
        ]
    })

    print("\n11.- Valuacion de Inventarios Finales")
    print("\n----- Inventario Final de Materiales -----")
    print(df)
    print("\n----- Inventario Final de Producto Terminado -----")
    print(df2)

def PresupuestoFinanciero(datos_redaccion, datos_balance):
    SaldoInicialMateriales = datos_balance['InventarioDeMateriales']
    ComprasTotalesT = datos_redaccion['ComprasTotalesT']
    MaterialDisponible = SaldoInicialMateriales + ComprasTotalesT #(=)Material Disponible
    TIFM = datos_redaccion['TIFM'] #Inventario Final Materiales
    MaterialesUtilizados = MaterialDisponible - TIFM #(=)
    TMODT = datos_redaccion['TMODT'] #Mano de Obra Direca
    TGIFT = datos_redaccion['TGIFT'] #Gastos de Fabricacion Indirectos
    CostoProduccion = MaterialesUtilizados + TMODT + TGIFT
    InventarioDeProductoTerminados = datos_balance['InventarioDeProductoTerminados']
    TotalProduccionDisponible = CostoProduccion + InventarioDeProductoTerminados
    TIFP = datos_redaccion['TIFP']  #Inventario Final de Productos Terminados
    CostoVentas = TotalProduccionDisponible - TIFP

    #Estado de Costo de Produccion y Ventas
    df = pd.DataFrame({
        "Concepto":[
            "Saldo Inicial de Materiales",
            "(+)Compras de Materiales",
            "(=)Material Disponible",
            "(-)Inventario Final de Materiales",
            "(=)Materiales Utilizados",
            "(+)Mano de Obra Directa",
            "(+)Gastos de Fabricacion Indirectos",
            "(=) Costo de Produccion",
            "(+)Inventario Inicial de Productos Terminados",
            "(=)Total de Produccion Disponible",
            "(-)Inventario Final de Productos Terminados",
            "(=)Costo de Ventas" 

        ],
        "Monto":[ 
            SaldoInicialMateriales,
            ComprasTotalesT,
            MaterialDisponible,
            TIFM,
            MaterialesUtilizados,
            TMODT,
            TGIFT,
            CostoProduccion,
            InventarioDeProductoTerminados,
            TotalProduccionDisponible,
            TIFP,
            CostoVentas
        ]
    })
    ISR = datos_redaccion['ISR']
    PTU = datos_redaccion['PTU']
    #Estado de Resultados
    TotalVentas2016 = datos_redaccion['TotalVentas2016']
    UtilidadBruta = TotalVentas2016 - CostoVentas #(-) Costo Ventas aqui son 2 Variables
    TGOT = datos_redaccion['TGOT'] #Gastos de Operacion
    UtilidadOperacion = UtilidadBruta - TGOT
    TISR = UtilidadOperacion * (ISR / 100)
    TPTU = UtilidadOperacion * (PTU / 100)
    UtilidadNeta = UtilidadOperacion - TISR - TPTU

    df2 = pd.DataFrame({
        "Concepto":[
            "Ventas",
            "(-)Costo Ventas",
            "(=)Utilidad Bruta",
            "(-)Gastos de Operacion",
            "(=)Utilidad de Operacion",
            "(-)ISR",
            "(-)PTU",
            "(=)Utilidad Neta" 

        ],
        "Monto":[
            TotalVentas2016,
            CostoVentas,
            UtilidadBruta,
            TGOT,
            UtilidadOperacion,
            TISR,
            TPTU,
            UtilidadNeta 
        ]
    })
    
    #Flujo Efectivo
    efectivo = datos_balance['efectivo']
    PorCobrar2016 = datos_redaccion['PorCobrar2016'] #Cobranza 2016
    clientes = datos_balance['clientes'] #Cobranza 2015
    TotalEntradas = PorCobrar2016 + clientes 
    EfectivoDisponible = efectivo + TotalEntradas
    Proveedores2016 = datos_redaccion['PorProveedores2016']
    Proovedores2015 = datos_redaccion['proveedores2015']
    PagoManoObra = datos_redaccion['TMODT']
    PagoGastosIndirectosFabricacion = datos_redaccion['PagoGastosIndirectosFabricacion'] 
    PagoGastosOperacion = datos_redaccion['PagoGastosOperacion']
    CompraActivoFijo = datos_redaccion['Equipo']
    ISR2015 = datos_balance['IsrPorPagar']
    ISR2016 = float(0)
    TotalSalidas = Proveedores2016 + Proovedores2015 + PagoManoObra + PagoGastosIndirectosFabricacion + PagoGastosOperacion + CompraActivoFijo + ISR2015 + ISR2016
    FlujoEfectivoActual = EfectivoDisponible - TotalSalidas

    df3 = pd.DataFrame({
        "Concepto":[ 
            "Saldo Inicial de Efectivo",
            "Entradas:",
            "Cobranza 2016",
            "Cobranza 2015",
            "Total Entradas",
            "Efectivo Disponible",
            "Salidas:",
            "Proveedores 2016",
            "Proveedores 2015",
            "Pago Mano de Obra Directa",
            "Pago Gastos Indirectos de Fabricacion",
            "Pago de Gastos de Operacion",
            "Compra de Activo Fijo (Maquinaria)",
            "Pago ISR 2015",
            "Pago ISR 2016",
            "Total de Salidas",
            "Flujo de Efectivo Actual"

        ],
        "Monto":[
            "",
            "", 
            PorCobrar2016,
            clientes,
            "",
            "",
            "",
            Proveedores2016,
            Proovedores2015,
            PagoManoObra,
            PagoGastosIndirectosFabricacion,
            PagoGastosOperacion,
            CompraActivoFijo,
            ISR2015,
            "-",
            "",
            ""

        ],
        "Monto 2":[
            efectivo,
            "",
            "", 
            "",
            TotalEntradas,
            EfectivoDisponible,
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            TotalSalidas,
            FlujoEfectivoActual
        ]
    })
    #Activo Circulante
    SaldoClientes = datos_redaccion['SaldoClientes']
    DeudoresDiversos = datos_balance['DeudoresDiversos']
    FuncionariosYEmpleados = datos_balance['FuncionariosYEmpleados']
    InventarioMateriales = datos_redaccion['TIFM']
    InventarioProductoTerminado = TIFP
    TotalActivoCirculante = FlujoEfectivoActual + SaldoClientes + DeudoresDiversos + FuncionariosYEmpleados + InventarioMateriales + InventarioProductoTerminado

    #NoCirculante
    TDepreciacion1 = datos_redaccion['TDepreciacion1']
    TDepreciacion2 = datos_redaccion['TDepreciacion2']
    TDepreciacionA = datos_balance['DepreciacionAcumulada']
    Terreno = datos_balance['Terreno']
    PlantaYEquipo = datos_balance['PlantaYEquipo'] + CompraActivoFijo
    DeprecionAcumulada = TDepreciacion1 + TDepreciacion2 + TDepreciacionA
    TotalActivoNoCirculante = Terreno + PlantaYEquipo - DeprecionAcumulada

    ActivoTotal = TotalActivoCirculante + TotalActivoNoCirculante

    #Pasivo Corto Plazo
    Proveedores = datos_redaccion['SaldoProveedores']
    DocumentosPorPagar = datos_balance['DocumentosPorPagar']
    IsrPorPagar = TISR
    PtuPorPagar = TPTU
    TotalPasivoCortoPlazo = Proveedores + DocumentosPorPagar + IsrPorPagar + PtuPorPagar

    #Largo Plazo
    PrestamosBancarios = datos_balance['PrestamosBancarios']
    TotalPasivoLargoPlazo = PrestamosBancarios

    PasivoTotal = TotalPasivoCortoPlazo + TotalPasivoLargoPlazo

    #Capital Contable
    CapitalContribuido = datos_balance['CapitalContribuido']
    CapitalGanado = datos_balance['CapitalGanado']
    UtilidadDelEjercicio = UtilidadNeta
    TotalCapitalContable = CapitalContribuido + CapitalGanado + UtilidadDelEjercicio

    PasivoCapital = PasivoTotal + TotalCapitalContable

    df4 = pd.DataFrame({
        "Concepto":[ 
            "Activo Circulante",
            "Efectivo",
            "Clientes",
            "Deudores Diversos",
            "Funcionarios y Empleados",
            "Inventario de Materiales",
            "Inventario de Producto Terminado",
            "Total de Activos Circulantes",
            "", 
            "Activo No Circulante",
            "Terreno",
            "Planta y Equipo",
            "Depreciacion Acumulada",
            "Total Activos No Circulante",
            "", 
            "ACTIVO TOTAL",
            "", 
            "PASIVO Corto Plazo",
            "Proveedores",
            "Documentos por Pagar",
            "ISR por Pagar",
            "PTU por Pagar",
            "Total Pasivo Corto Plazo",
            "", 
            "Largo Plazo",
            "Prestamos Bancarios",
            "Total Pasivo Largo Plazo",
            "", 
            "PASIVO TOTAL",
            "", 
            "Capital Contable",
            "Capital Contribuido",
            "Capital Ganado",
            "Utilidad del Ejercicio",
            "Total Capital Contable",
            "SUMA DE PASIVO Y CAPITAL"

        ],
        "Monto":[
            "",
            FlujoEfectivoActual, 
            SaldoClientes,
            DeudoresDiversos,
            FuncionariosYEmpleados,
            InventarioMateriales,
            InventarioProductoTerminado,
            "", 
            "", 
            "", 
            Terreno,
            PlantaYEquipo,
            DeprecionAcumulada,
            "", 
            "", 
            "", 
            "", 
            "", 
            Proveedores,
            DocumentosPorPagar,
            IsrPorPagar,
            PtuPorPagar,
            "", 
            "",
            "",
            PrestamosBancarios,  
            "", 
            "", 
            "", 
            "", 
            "", 
            CapitalContribuido,
            CapitalGanado,
            UtilidadDelEjercicio,
            "", 
            "", 

        ],
        "Monto 2":[ 
            "", 
            "", 
            "", 
            "", 
            "",
            "",  
            "", 
            TotalActivoCirculante,
            "", 
            "", 
            "", 
            "", 
            "", 
            TotalActivoNoCirculante,
            "", 
            ActivoTotal,
            "", 
            "", 
            "", 
            "", 
            "", 
            "", 
            TotalPasivoCortoPlazo,
            "", 
            "", 
            "", 
            TotalPasivoLargoPlazo,
            "", 
            PasivoTotal,
            "", 
            "", 
            "", 
            "", 
            "", 
            TotalCapitalContable,
            PasivoCapital

        ]
    })

    print("\n----- Estado de Costo de Produccion y Ventas -----")
    print(df)
    print("\n----- Estado de Resultados -----")
    print(df2)
    print("\n----- Estado de Flujo de Efectivo")
    print(df3)
    print("\n ----- Balance General -----")
    print(df4)

def main():
    datos_redaccion = {}
    datos_balance = {}

    while(True):
        try:
            print("1.- Ingresar Balance General")
            print("2.- Ingresar Redaccion")
            print("3.- Presupuesto Maestro")
            print("4.- Salir")
            opcion = int(input("Seleccione una opcion: "))

            if opcion == 1:
                datos_balance = BalanceGeneral()

            elif opcion == 2:
                datos_redaccion = Redaccion()

            elif opcion == 3:
                if not datos_redaccion:
                    print("Primero debe ingresar la redacción para obtener los datos de productos.")
                elif not datos_balance:
                    print("Primero debe ingresar el balance general para obtener el saldo de clientes.")

                else:
                    PresupuestoVentas(datos_redaccion)
                    DeterminacionSaldoClientesYFlujosEntrada(datos_redaccion, datos_balance)
                    PresupuestoProduccion(datos_redaccion)
                    PresupuestoRequerimientoMateriales(datos_redaccion)
                    PresupuestoCompraMateriales(datos_redaccion)
                    DeterminacionSaldoProveedores(datos_balance, datos_redaccion)
                    PresupuestoManoObraDirecta(datos_redaccion)
                    PresupuestoGastosIndirectos(datos_redaccion)
                    PresupuestoGastosOperacion(datos_redaccion)
                    DeterminacionCostoUnitarioProductosTerminados(datos_redaccion)
                    ValuacionInventariosFinales(datos_redaccion)
                    PresupuestoFinanciero(datos_redaccion, datos_balance)

            elif opcion == 4:
                print("Saliendo del programa...")
                break

        except ValueError:
            print("Error: Debe ingresar un valor numérico válido.")
        except KeyError as e:
            print(f"\nError: Falta el dato {e}")
        except Exception as e:
            print(f"\nError inesperado: {e}")

if __name__ == "__main__":
    main()