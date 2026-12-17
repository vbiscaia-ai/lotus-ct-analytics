"""ETL de exportações locais autorizadas — Lotus CT Analytics.
As saídas podem conter dados pessoais e devem permanecer privadas.
O parser textual de treinos extrai apenas data e dia da semana.
"""
import argparse
import logging
import pandas as pd
import re
from datetime import datetime, timedelta
from pathlib import Path
from bs4 import BeautifulSoup

class LotusCT_ETL:
    def __init__(self, base_dir, output_dir=None):
        self.base_dir = Path(base_dir)
        self.dir_treinos = self.base_dir / "treinos"
        self.dir_checkin = self.base_dir / "checkins"
        self.dir_ocupacao = self.base_dir / "ocupacao"
        self.dir_saida = Path(output_dir) if output_dir else self.base_dir.parent / "trusted"
        self.dir_saida.mkdir(parents=True, exist_ok=True)

    def _extract_start_date_from_filename(self, filename):
        match = re.search(r"(\d{4}-\d{2}-\d{2})", filename)
        if match:
            try: return pd.to_datetime(match.group(1), format='%Y-%m-%d')
            except (ValueError, TypeError): 
                try: return pd.to_datetime(match.group(1), format='%Y-%d-%m')
                except (ValueError, TypeError): return None
        return None

    def _format_excel_day_record(self, current_day, current_date, day_data):
        if not any(day_data.values()): return None
        return {
            "Data": current_date.strftime('%d/%m/%Y') if pd.notna(current_date) else None,
            "Dia_Semana": current_day,
            "Warm_Up": "\n".join(day_data["warmup"]).strip(),
            "Skill": "\n".join(day_data["skill"]).strip(),
            "Strength": "\n".join(day_data["strength"]).strip(),
            "WOD": "\n".join(day_data["wod"]).strip(),
            "Accessory": "\n".join(day_data["accessory"]).strip(),
            "Objetivo": "\n".join(day_data["foco"]).strip()
        }

    def _parse_excel_workout(self, file_path):
        df_raw = pd.read_excel(file_path, header=None)
        # Matriz semanal gerada por modelo.py, além do layout histórico.
        matriz = pd.read_excel(file_path)
        if {'Dia_Semana', 'Wod', 'Warm_Up', 'Skill', 'Strength', 'Accessory', 'Objetivo'}.issubset(matriz.columns):
            inicio = self._extract_start_date_from_filename(file_path.name)
            if inicio is None:
                raise ValueError('Data inicial ausente no nome da matriz')
            offsets = {'Segunda': 0, 'Terça': 1, 'Quarta': 2, 'Quinta': 3, 'Sexta': 4, 'Sábado': 5, 'Domingo': 6}
            matriz = matriz.rename(columns={'Wod': 'WOD'})
            matriz['Data'] = (inicio + pd.to_timedelta(matriz['Dia_Semana'].map(offsets), unit='D')).dt.strftime('%d/%m/%Y')
            return matriz[['Data', 'Dia_Semana', 'Warm_Up', 'Skill', 'Strength', 'WOD', 'Accessory', 'Objetivo']].dropna(subset=['Data'])
        records = []
        dias_semana_kw = ["SEGUNDA", "TERÇA", "TERCA", "QUARTA", "QUINTA", "SEXTA", "SÁBADO", "SABADO", "DOMINGO"]
        day_offset_map = {"SEGUNDA": 0, "TERÇA": 1, "TERCA": 1, "QUARTA": 2, "QUINTA": 3, "SEXTA": 4, "SÁBADO": 5, "SABADO": 5, "DOMINGO": 6}
        start_date_fn = self._extract_start_date_from_filename(file_path.name)
        current_day, current_date, headers, day_data = None, pd.NaT, {}, {"warmup": [], "skill": [], "strength": [], "wod": [], "accessory": [], "foco": []}

        for idx, row in df_raw.iterrows():
            matched_day = None
            for col_idx in [0, 1]:
                if col_idx < len(row) and pd.notna(row.values[col_idx]):
                    val_str = str(row.values[col_idx]).strip().upper()
                    matched_day = next((d for d in dias_semana_kw if val_str.startswith(d)), None)
                    if matched_day: break
            if matched_day:
                if current_day:
                    rec = self._format_excel_day_record(current_day, current_date, day_data)
                    if rec: records.append(rec)
                current_day = matched_day.capitalize()
                day_data = {"warmup": [], "skill": [], "strength": [], "wod": [], "accessory": [], "foco": []}
                headers = {}
                current_date = pd.NaT
                for cell in row.values:
                    if pd.notna(cell):
                        if isinstance(cell, (pd.Timestamp, datetime)): current_date = cell; break
                        match_dt = re.search(r"(\d{2}/\d{2}/\d{2,4})", str(cell))
                        if match_dt: current_date = pd.to_datetime(match_dt.group(1), dayfirst=True, errors="coerce"); break
                if pd.isna(current_date) and pd.notna(start_date_fn): current_date = start_date_fn + timedelta(days=day_offset_map.get(matched_day, 0))
            row_str_full = " ".join([str(c) for c in row.values if pd.notna(c)]).upper()
            if any(k in row_str_full for k in ["WARM", "WOD", "SKILL", "STRENGTH", "STRENGHT", "ACCESSORY", "OBJETIVO", "FOCO"]):
                for col_idx, cell_val in enumerate(row.values):
                    val = str(cell_val).strip().lower() if pd.notna(cell_val) else ""
                    if "warm" in val: headers[col_idx] = "warmup"
                    elif "skill" in val: headers[col_idx] = "skill"
                    elif "strength" in val or "strenght" in val: headers[col_idx] = "strength"
                    elif "wod" in val: headers[col_idx] = "wod"
                    elif "access" in val: headers[col_idx] = "accessory"
                    elif "objetivo" in val or "foco" in val: headers[col_idx] = "foco"
            if headers and current_day:
                for col_idx, key in headers.items():
                    if col_idx < len(row.values) and pd.notna(row.values[col_idx]):
                        txt = str(row.values[col_idx]).strip()
                        if txt and txt.lower() not in ["warm up", "warmup", "skill", "strength", "strenght", "wod", "accessory", "objetivo", "foco", "nan"] and txt.upper() not in dias_semana_kw:
                            day_data[key].append(txt)
        if current_day:
            rec = self._format_excel_day_record(current_day, current_date, day_data)
            if rec: records.append(rec)
        
        df_res = pd.DataFrame(records)
        if not df_res.empty and 'Data' in df_res.columns:
            df_res = df_res.drop_duplicates(subset=['Data'])
        return df_res

    def _parse_text_workout(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
        except UnicodeDecodeError:
            with open(file_path, 'r', encoding='latin1') as f: content = f.read()

        padrao_dias = r'(?m)(?=^[🏋️\s]*(?:SEGUNDA|TERÇA|QUARTA|QUINTA|SEXTA|SÁBADO|DOMINGO|SEG|TER|QUA|QUI|SEX|SÁB|DOM))'
        blocos = re.split(padrao_dias, content, flags=re.IGNORECASE)
        records = []
        start_date_fn = self._extract_start_date_from_filename(file_path.name)
        dias_map = {"SEG": "Segunda", "SEGUNDA": "Segunda", "TER": "Terça", "TERÇA": "Terça", "QUA": "Quarta", "QUARTA": "Quarta", "QUI": "Quinta", "QUINTA": "Quinta", "SEX": "Sexta", "SEXTA": "Sexta", "SÁB": "Sábado", "SAB": "Sábado", "SÁBADO": "Sábado", "DOM": "Domingo", "DOMINGO": "Domingo"}

        for bloco in blocos:
            if not bloco.strip(): continue
            header_match = re.search(r'(SEGUNDA|TERÇA|QUARTA|QUINTA|SEXTA|SÁBADO|DOMINGO|SEG|TER|QUA|QUI|SEX|SÁB|DOM)', bloco, re.IGNORECASE)
            if not header_match: continue
            dia_chave = next((k for k in dias_map.keys() if header_match.group(1).upper().startswith(k)), None)
            if not dia_chave: continue
            
            data_match = re.search(r'(\d{2}/\d{2})', bloco[:50])
            data_completa = None
            if data_match:
                ano = re.search(r'(\d{4})', file_path.name)
                ano = ano.group(1) if ano else None
                if ano is None: continue
                try: data_completa = pd.to_datetime(f"{data_match.group(1)}/{ano}", format='%d/%m/%Y')
                except (ValueError, TypeError): pass
            
            records.append({
                "Data": data_completa.strftime('%d/%m/%Y') if pd.notna(data_completa) else None,
                "Dia_Semana": dias_map[dia_chave],
                "Warm_Up": "", "Skill": "", "Strength": "", "WOD": "", "Accessory": "", "Objetivo": ""
            })
        return pd.DataFrame(records)

    def processar_treinos(self):
        print("\n--- Processando Treinos ---")
        all_dfs = []
        for f in self.dir_treinos.glob("*"):
            if f.is_file() and f.suffix.lower() in {".xlsx", ".txt"} and not f.name.startswith("~$"):
                try:
                    df = self._parse_excel_workout(f) if f.suffix.lower() == '.xlsx' else self._parse_text_workout(f)
                    if not df.empty: 
                        all_dfs.append(df)
                        logging.info("Arquivo de treino processado")
                except Exception as e: 
                    logging.warning("Falha na leitura de treino: %s", type(e).__name__)
        if all_dfs:
            df_final = pd.concat(all_dfs, ignore_index=True).drop_duplicates(subset=['Data'])
            df_final.to_excel(self.dir_saida / "Dimensao_Treinos_Final_Unificada.xlsx", index=False)
            print(f" ✅ Total de dias de treino unificados: {df_final.shape[0]}")
            return df_final.shape[0]
        return 0

    def processar_checkins(self):
        print("\n--- Processando Check-ins ---")
        all_dfs = []
        arquivos = [f for f in self.dir_checkin.rglob("*") if f.is_file() and f.suffix.lower() in {".html", ".htm", ".xls"} and not f.name.startswith("~$")]
        
        for f in arquivos:
            try:
                with open(f, 'r', encoding='latin1', errors='ignore') as file_obj:
                    conteudo = file_obj.read()
                
                soup = BeautifulSoup(conteudo, 'html.parser')
                linhas = [[cell.get_text(strip=True) for cell in row.find_all(['td', 'th'])] 
                          for row in soup.find_all('tr')]
                
                if linhas:
                    df = pd.DataFrame(linhas)
                    if df.shape[1] < 5:
                        raise ValueError("Tabela com menos de cinco colunas")
                    df_clean = df.iloc[:, :5].copy()
                    df_clean.columns = ['Cliente', 'Programa', 'Data_Treino', 'Data_Checkin', 'Origem']
                    df_clean = df_clean[~df_clean['Cliente'].fillna('').astype(str).str.strip().str.lower().isin(['cliente', 'nome', 'nan', ''])]
                    all_dfs.append(df_clean)
            except Exception as e:
                logging.warning("Falha na leitura de check-in: %s", type(e).__name__)
                
        if all_dfs:
            df_final = pd.concat(all_dfs, ignore_index=True)
            df_final.to_excel(self.dir_saida / "Fato_Checkin_Unificada.xlsx", index=False)
            print(f" ✅ Total de check-ins unificados: {df_final.shape[0]}")
            return df_final.shape[0]
        return 0

    def processar_ocupacao(self):
        print("\n--- Processando Ocupação ---")
        all_dfs = []
        for f in self.dir_ocupacao.rglob("*.xlsx"):
            try:
                df = pd.read_excel(f, dtype=str)
                all_dfs.append(df)
            except Exception as exc:
                logging.warning("Falha na leitura de ocupação: %s", type(exc).__name__)
        # Apenas o CSV RAW do extrator: não repetir os subconjuntos CrossFit/Open Box.
        for f in self.dir_ocupacao.rglob("ocupacao_raw.csv"):
            all_dfs.append(pd.read_csv(f, dtype=str))
        if all_dfs:
            df_final = pd.concat(all_dfs, ignore_index=True)
            df_final.to_excel(self.dir_saida / "Fato_Ocupacao_Unificada.xlsx", index=False)
            print(f" ✅ Total de linhas de ocupação: {df_final.shape[0]}")
            return df_final.shape[0]
        return 0

    def executar_tudo(self):
        qtd_t = self.processar_treinos()
        qtd_c = self.processar_checkins()
        qtd_o = self.processar_ocupacao()
        print(f"\nResumo Final: Treinos: {qtd_t} | Check-ins: {qtd_c} | Ocupação: {qtd_o}")

def main():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=root / "data" / "raw")
    parser.add_argument("--output-dir", type=Path, default=root / "data" / "trusted")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    for folder in ("treinos", "checkins", "ocupacao"):
        if not (args.input_dir / folder).is_dir():
            parser.error(f"Pasta de entrada ausente: {folder}")
    LotusCT_ETL(args.input_dir, args.output_dir).executar_tudo()


if __name__ == "__main__":
    main()
