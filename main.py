import os
import shutil
import json
from pathlib import Path
from datetime import datetime


JSON_FILE = "node_modules_history.json"
from datetime import datetime


JSON_FILE = "node_modules_history.json"


def load_history() -> dict:
    """
    Load the history from JSON file.
    
    Returns:
        Dictionary with root paths and their node_modules entries
    """
    if os.path.exists(JSON_FILE):
        try:
            with open(JSON_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"⚠️  Erro ao carregar histórico: {e}")
            return {}
    return {}


def save_history(history: dict) -> None:
    """
    Save the history to JSON file.
    
    Args:
        history: Dictionary with root paths and their node_modules entries
    """
    try:
        with open(JSON_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️  Erro ao salvar histórico: {e}")


def find_node_modules(root_path: str, history: dict) -> list[dict]:
    """
    Recursively find all node_modules folders in the given root path.
    
    Args:
        root_path: The root directory to start searching from
        history: Existing history data
        
    Returns:
        A list of dictionaries with path and status
    """
    node_modules_list = []
    existing_paths = {item['path']: item for item in history.get(root_path, {}).get('node_modules', [])}
    
    try:
        for dirpath, dirnames, _ in os.walk(root_path):
            # Check if node_modules is in the current directory
            if 'node_modules' in dirnames:
                node_modules_path = os.path.join(dirpath, 'node_modules')
                
                # Check if this path was in history
                if node_modules_path in existing_paths:
                    # Keep existing status if it was deleted, otherwise mark as existente
                    old_status = existing_paths[node_modules_path]['status']
                    status = old_status if old_status == 'deletado' else 'existente'
                else:
                    status = 'existente'
                
                node_modules_list.append({
                    'path': node_modules_path,
                    'status': status,
                    'found_at': datetime.now().isoformat()
                })
                
                # Remove node_modules from dirnames to avoid traversing into it
                dirnames.remove('node_modules')
    except PermissionError as e:
        print(f"⚠️  Permissão negada ao acessar: {e}")
    except Exception as e:
        print(f"⚠️  Erro ao buscar pastas: {e}")
    
    return node_modules_list


def find_dist(root_path: str, history: dict) -> list[dict]:
    """
    Recursively find all dist folders in the given root path.
    
    Args:
        root_path: The root directory to start searching from
        history: Existing history data
        
    Returns:
        A list of dictionaries with path and status
    """
    dist_list = []
    existing_paths = {item['path']: item for item in history.get(root_path, {}).get('dist', [])}
    
    try:
        for dirpath, dirnames, _ in os.walk(root_path):
            # Check if dist is in the current directory
            if 'dist' in dirnames:
                dist_path = os.path.join(dirpath, 'dist')
                
                # Check if this path was in history
                if dist_path in existing_paths:
                    # Keep existing status if it was deleted, otherwise mark as existente
                    old_status = existing_paths[dist_path]['status']
                    status = old_status if old_status == 'deletado' else 'existente'
                else:
                    status = 'existente'
                
                dist_list.append({
                    'path': dist_path,
                    'status': status,
                    'found_at': datetime.now().isoformat()
                })
                
                # Remove dist from dirnames to avoid traversing into it
                dirnames.remove('dist')
    except PermissionError as e:
        print(f"⚠️  Permissão negada ao acessar: {e}")
    except Exception as e:
        print(f"⚠️  Erro ao buscar pastas: {e}")
    
    return dist_list


def find_coverage(root_path: str, history: dict) -> list[dict]:
    """
    Recursively find all coverage folders in the given root path.
    
    Args:
        root_path: The root directory to start searching from
        history: Existing history data
        
    Returns:
        A list of dictionaries with path and status
    """
    coverage_list = []
    existing_paths = {item['path']: item for item in history.get(root_path, {}).get('coverage', [])}
    
    try:
        for dirpath, dirnames, _ in os.walk(root_path):
            if 'coverage' in dirnames:
                coverage_path = os.path.join(dirpath, 'coverage')
                
                if coverage_path in existing_paths:
                    old_status = existing_paths[coverage_path]['status']
                    status = old_status if old_status == 'deletado' else 'existente'
                else:
                    status = 'existente'
                
                coverage_list.append({
                    'path': coverage_path,
                    'status': status,
                    'found_at': datetime.now().isoformat()
                })
                
                dirnames.remove('coverage')
    except PermissionError as e:
        print(f"⚠️  Permissão negada ao acessar: {e}")
    except Exception as e:
        print(f"⚠️  Erro ao buscar pastas: {e}")
    
    return coverage_list


def find_scannerwork(root_path: str, history: dict) -> list[dict]:
    """
    Recursively find all .scannerwork folders in the given root path.
    
    Args:
        root_path: The root directory to start searching from
        history: Existing history data
        
    Returns:
        A list of dictionaries with path and status
    """
    scannerwork_list = []
    existing_paths = {item['path']: item for item in history.get(root_path, {}).get('scannerwork', [])}
    
    try:
        for dirpath, dirnames, _ in os.walk(root_path):
            if '.scannerwork' in dirnames:
                scannerwork_path = os.path.join(dirpath, '.scannerwork')
                
                if scannerwork_path in existing_paths:
                    old_status = existing_paths[scannerwork_path]['status']
                    status = old_status if old_status == 'deletado' else 'existente'
                else:
                    status = 'existente'
                
                scannerwork_list.append({
                    'path': scannerwork_path,
                    'status': status,
                    'found_at': datetime.now().isoformat()
                })
                
                dirnames.remove('.scannerwork')
    except PermissionError as e:
        print(f"⚠️  Permissão negada ao acessar: {e}")
    except Exception as e:
        print(f"⚠️  Erro ao buscar pastas: {e}")
    
    return scannerwork_list


def delete_node_modules(root_path: str, node_modules_list: list[dict], history: dict) -> tuple[int, int]:
    """
    Delete all node_modules folders from the given list.
    
    Args:
        root_path: The root path being processed
        node_modules_list: List of node_modules dictionaries with path and status
        history: History dictionary to save after each deletion
        
    Returns:
        Tuple of (successful_deletions, failed_deletions)
    """
    success_count = 0
    failed_count = 0
    
    for item in node_modules_list:
        path = item['path']
        
        # Skip if already deleted
        if item['status'] == 'deletado':
            continue
            
        try:
            print(f"🗑️  Deletando: {path}")
            shutil.rmtree(path)
            item['status'] = 'deletado'
            item['deleted_at'] = datetime.now().isoformat()
            success_count += 1
            print(f"✅ Deletado com sucesso!")
            
            # Save history after each successful deletion
            history[root_path] = {
                'last_scan': datetime.now().isoformat(),
                'node_modules': node_modules_list
            }
            save_history(history)
            
        except PermissionError:
            print(f"❌ Erro de permissão ao deletar: {path}")
            failed_count += 1
        except Exception as e:
            print(f"❌ Erro ao deletar {path}: {e}")
            failed_count += 1
    
    return success_count, failed_count


def delete_dist(root_path: str, dist_list: list[dict], history: dict) -> tuple[int, int]:
    """
    Delete all dist folders from the given list.
    
    Args:
        root_path: The root path being processed
        dist_list: List of dist dictionaries with path and status
        history: History dictionary to save after each deletion
        
    Returns:
        Tuple of (successful_deletions, failed_deletions)
    """
    success_count = 0
    failed_count = 0
    
    for item in dist_list:
        path = item['path']
        
        # Skip if already deleted
        if item['status'] == 'deletado':
            continue
            
        try:
            print(f"🗑️  Deletando: {path}")
            shutil.rmtree(path)
            item['status'] = 'deletado'
            item['deleted_at'] = datetime.now().isoformat()
            success_count += 1
            print(f"✅ Deletado com sucesso!")
            
            # Save history after each successful deletion
            history[root_path]['dist'] = dist_list
            history[root_path]['last_scan'] = datetime.now().isoformat()
            save_history(history)
            
        except PermissionError:
            print(f"❌ Erro de permissão ao deletar: {path}")
            failed_count += 1
        except Exception as e:
            print(f"❌ Erro ao deletar {path}: {e}")
            failed_count += 1
    
    return success_count, failed_count


def delete_coverage(root_path: str, coverage_list: list[dict], history: dict) -> tuple[int, int]:
    """
    Delete all coverage folders from the given list.
    
    Args:
        root_path: The root path being processed
        coverage_list: List of coverage dictionaries with path and status
        history: History dictionary to save after each deletion
        
    Returns:
        Tuple of (successful_deletions, failed_deletions)
    """
    success_count = 0
    failed_count = 0
    
    for item in coverage_list:
        path = item['path']
        
        if item['status'] == 'deletado':
            continue
            
        try:
            print(f"🗑️  Deletando: {path}")
            shutil.rmtree(path)
            item['status'] = 'deletado'
            item['deleted_at'] = datetime.now().isoformat()
            success_count += 1
            print("✅ Deletado com sucesso!")
            
            history[root_path]['coverage'] = coverage_list
            history[root_path]['last_scan'] = datetime.now().isoformat()
            save_history(history)
            
        except PermissionError:
            print(f"❌ Erro de permissão ao deletar: {path}")
            failed_count += 1
        except Exception as e:
            print(f"❌ Erro ao deletar {path}: {e}")
            failed_count += 1
    
    return success_count, failed_count


def delete_scannerwork(root_path: str, scannerwork_list: list[dict], history: dict) -> tuple[int, int]:
    """
    Delete all .scannerwork folders from the given list.
    
    Args:
        root_path: The root path being processed
        scannerwork_list: List of scannerwork dictionaries with path and status
        history: History dictionary to save after each deletion
        
    Returns:
        Tuple of (successful_deletions, failed_deletions)
    """
    success_count = 0
    failed_count = 0
    
    for item in scannerwork_list:
        path = item['path']
        
        if item['status'] == 'deletado':
            continue
            
        try:
            print(f"🗑️  Deletando: {path}")
            shutil.rmtree(path)
            item['status'] = 'deletado'
            item['deleted_at'] = datetime.now().isoformat()
            success_count += 1
            print("✅ Deletado com sucesso!")
            
            history[root_path]['scannerwork'] = scannerwork_list
            history[root_path]['last_scan'] = datetime.now().isoformat()
            save_history(history)
            
        except PermissionError:
            print(f"❌ Erro de permissão ao deletar: {path}")
            failed_count += 1
        except Exception as e:
            print(f"❌ Erro ao deletar {path}: {e}")
            failed_count += 1
    
    return success_count, failed_count


def main():
    print("=" * 60)
    print("🧹 Limpador de node_modules")
    print("=" * 60)
    print()
    
    # Load existing history
    history = load_history()
    
    # Ask for the folder path
    folder_path = input("📁 Digite o caminho da pasta para buscar node_modules: ").strip()
    
    # Remove quotes if user pasted a path with quotes
    folder_path = folder_path.strip('"').strip("'")
    
    # Normalize path
    folder_path = os.path.abspath(folder_path)
    
    # Validate path
    if not os.path.exists(folder_path):
        print(f"❌ Erro: O caminho '{folder_path}' não existe!")
        return
    
    if not os.path.isdir(folder_path):
        print(f"❌ Erro: '{folder_path}' não é uma pasta!")
        return
    
    print(f"\n🔍 Buscando pastas node_modules em: {folder_path}")
    print("⏳ Aguarde, isso pode levar alguns momentos...\n")
    
    # Find all folders
    node_modules_list = find_node_modules(folder_path, history)
    dist_list = find_dist(folder_path, history)
    coverage_list = find_coverage(folder_path, history)
    scannerwork_list = find_scannerwork(folder_path, history)
    
    if not node_modules_list and not dist_list and not coverage_list and not scannerwork_list:
        print("✨ Nenhuma pasta encontrada!")
        return
    
    # Save history after scan
    history[folder_path] = {
        'last_scan': datetime.now().isoformat(),
        'node_modules': node_modules_list,
        'dist': dist_list,
        'coverage': coverage_list,
        'scannerwork': scannerwork_list
    }
    save_history(history)
    
    # Display found folders
    nm_existentes = [item for item in node_modules_list if item['status'] == 'existente']
    nm_deletados = [item for item in node_modules_list if item['status'] == 'deletado']
    dist_existentes = [item for item in dist_list if item['status'] == 'existente']
    dist_deletados = [item for item in dist_list if item['status'] == 'deletado']
    coverage_existentes = [item for item in coverage_list if item['status'] == 'existente']
    coverage_deletados = [item for item in coverage_list if item['status'] == 'deletado']
    scannerwork_existentes = [item for item in scannerwork_list if item['status'] == 'existente']
    scannerwork_deletados = [item for item in scannerwork_list if item['status'] == 'deletado']
    
    print(f"📦 Encontradas {len(node_modules_list)} pasta(s) node_modules:")
    print(f"   ✅ Existentes: {len(nm_existentes)}")
    print(f"   🗑️  Já deletadas: {len(nm_deletados)}")
    
    print(f"\n📦 Encontradas {len(dist_list)} pasta(s) dist:")
    print(f"   ✅ Existentes: {len(dist_existentes)}")
    print(f"   🗑️  Já deletadas: {len(dist_deletados)}")
    
    print(f"\n📦 Encontradas {len(coverage_list)} pasta(s) coverage:")
    print(f"   ✅ Existentes: {len(coverage_existentes)}")
    print(f"   🗑️  Já deletadas: {len(coverage_deletados)}")
    
    print(f"\n📦 Encontradas {len(scannerwork_list)} pasta(s) .scannerwork:")
    print(f"   ✅ Existentes: {len(scannerwork_existentes)}")
    print(f"   🗑️  Já deletadas: {len(scannerwork_deletados)}\n")
    
    if nm_existentes:
        print("Pastas node_modules existentes:")
        for i, item in enumerate(nm_existentes, 1):
            print(f"{i}. {item['path']}")
    
    if dist_existentes:
        print("\nPastas dist existentes:")
        for i, item in enumerate(dist_existentes, 1):
            print(f"{i}. {item['path']}")
    
    if coverage_existentes:
        print("\nPastas coverage existentes:")
        for i, item in enumerate(coverage_existentes, 1):
            print(f"{i}. {item['path']}")
    
    if scannerwork_existentes:
        print("\nPastas .scannerwork existentes:")
        for i, item in enumerate(scannerwork_existentes, 1):
            print(f"{i}. {item['path']}")
    
    all_deletados = nm_deletados + dist_deletados + coverage_deletados + scannerwork_deletados
    if all_deletados:
        print("\nPastas já deletadas anteriormente:")
        for i, item in enumerate(all_deletados, 1):
            print(f"{i}. {item['path']}")
    
    print()
    
    total_existentes = len(nm_existentes) + len(dist_existentes) + len(coverage_existentes) + len(scannerwork_existentes)
    
    if total_existentes == 0:
        print("✨ Nenhuma pasta existente para deletar!")
        # Still save the history
        history[folder_path] = {
            'last_scan': datetime.now().isoformat(),
            'node_modules': node_modules_list,
            'dist': dist_list,
            'coverage': coverage_list,
            'scannerwork': scannerwork_list
        }
        save_history(history)
        return
    
    # Ask for confirmation
    confirmation = input(f"⚠️  Deseja deletar {total_existentes} pasta(s) existente(s)? (s/n): ").strip().lower()
    
    if confirmation not in ['s', 'sim', 'y', 'yes']:
        print("❌ Operação cancelada pelo usuário.")
        # Save the scan results anyway
        history[folder_path] = {
            'last_scan': datetime.now().isoformat(),
            'node_modules': node_modules_list,
            'dist': dist_list,
            'coverage': coverage_list,
            'scannerwork': scannerwork_list
        }
        save_history(history)
        return
    
    print("\n🚀 Iniciando deleção...\n")
    
    # Delete all folders (history is saved after each deletion)
    nm_success, nm_failed = delete_node_modules(folder_path, node_modules_list, history)
    dist_success, dist_failed = delete_dist(folder_path, dist_list, history)
    coverage_success, coverage_failed = delete_coverage(folder_path, coverage_list, history)
    scannerwork_success, scannerwork_failed = delete_scannerwork(folder_path, scannerwork_list, history)
    
    # Summary
    print()
    print("=" * 60)
    print("📊 Resumo:")
    print("\nnode_modules:")
    print(f"  ✅ Deletadas com sucesso: {nm_success}")
    print(f"  ❌ Falhas: {nm_failed}")
    print("\ndist:")
    print(f"  ✅ Deletadas com sucesso: {dist_success}")
    print(f"  ❌ Falhas: {dist_failed}")
    print("\ncoverage:")
    print(f"  ✅ Deletadas com sucesso: {coverage_success}")
    print(f"  ❌ Falhas: {coverage_failed}")
    print("\n.scannerwork:")
    print(f"  ✅ Deletadas com sucesso: {scannerwork_success}")
    print(f"  ❌ Falhas: {scannerwork_failed}")
    print(f"\n📝 Histórico salvo em: {JSON_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
