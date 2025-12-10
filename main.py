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
    
    # Find all node_modules folders
    node_modules_list = find_node_modules(folder_path, history)
    
    if not node_modules_list:
        print("✨ Nenhuma pasta node_modules encontrada!")
        return
    
    # Save history after scan
    history[folder_path] = {
        'last_scan': datetime.now().isoformat(),
        'node_modules': node_modules_list
    }
    save_history(history)
    
    # Display found folders
    existentes = [item for item in node_modules_list if item['status'] == 'existente']
    deletados = [item for item in node_modules_list if item['status'] == 'deletado']
    
    print(f"📦 Encontradas {len(node_modules_list)} pasta(s) node_modules:")
    print(f"   ✅ Existentes: {len(existentes)}")
    print(f"   🗑️  Já deletadas: {len(deletados)}\n")
    
    if existentes:
        print("Pastas existentes:")
        for i, item in enumerate(existentes, 1):
            print(f"{i}. {item['path']}")
    
    if deletados:
        print(f"\nPastas já deletadas anteriormente:")
        for i, item in enumerate(deletados, 1):
            print(f"{i}. {item['path']}")
    
    print()
    
    if not existentes:
        print("✨ Nenhuma pasta node_modules existente para deletar!")
        # Still save the history
        history[folder_path] = {
            'last_scan': datetime.now().isoformat(),
            'node_modules': node_modules_list
        }
        save_history(history)
        return
    
    # Ask for confirmation
    confirmation = input(f"⚠️  Deseja deletar {len(existentes)} pasta(s) existente(s)? (s/n): ").strip().lower()
    
    if confirmation not in ['s', 'sim', 'y', 'yes']:
        print("❌ Operação cancelada pelo usuário.")
        # Save the scan results anyway
        history[folder_path] = {
            'last_scan': datetime.now().isoformat(),
            'node_modules': node_modules_list
        }
        save_history(history)
        return
    
    print("\n🚀 Iniciando deleção...\n")
    
    # Delete the folders (history is saved after each deletion)
    success, failed = delete_node_modules(folder_path, node_modules_list, history)
    
    # Summary
    print()
    print("=" * 60)
    print("📊 Resumo:")
    print(f"✅ Deletadas com sucesso: {success}")
    print(f"❌ Falhas: {failed}")
    print(f"📝 Histórico salvo em: {JSON_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
