import pandas as pd

def load_inventory(filename: str = "inventory.csv") -> pd.DataFrame:
    """Carga el inventario CSV en un DataFrame."""
    try:
        df = pd.read_csv(filename)
        print(f"✅ Inventario cargado: {len(df)} servidores")
        return df
    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: {filename}")
        return pd.DataFrame()

def filter_windows_servers(df: pd.DataFrame) -> pd.DataFrame:
    """Filtra servidores con Windows Server."""
    windows = df[df["os"].str.contains("Windows Server")]
    print(f"\n🪟 Servidores Windows: {len(windows)}")
    return windows

def filter_low_ram(df: pd.DataFrame) -> pd.DataFrame:
    """Filtra servidores con menos de 4GB de RAM."""
    low_ram = df[df["ram_gb"] < 4]
    print(f"\n⚠️  Servidores con menos de 4GB RAM: {len(low_ram)}")
    return low_ram

def group_by_department(df: pd.DataFrame) -> None:
    """Agrupa servidores por departamento."""
    grouped = df.groupby("department")["hostname"].count().reset_index()
    grouped.columns = ["Departamento", "Total Servidores"]
    grouped = grouped.sort_values("Total Servidores", ascending=False)
    print("\n📊 Servidores por departamento:")
    print(grouped.to_string(index=False))

def generate_report(df: pd.DataFrame, filename: str = "report.xlsx") -> None:
    """Genera un informe Excel con los servidores vulnerables."""
    vulnerable = pd.concat([
        filter_windows_servers(df),
        filter_low_ram(df)
    ]).drop_duplicates()

    vulnerable.to_excel(filename, index=False)
    print(f"\n📈 Informe Excel generado: {filename}")

if __name__ == "__main__":
    df = load_inventory()
    if not df.empty:
        filter_windows_servers(df)
        filter_low_ram(df)
        group_by_department(df)
        generate_report(df)