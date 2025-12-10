import os
import shutil
from pathlib import Path


def find_node_modules(root_path: str) -> list[str]:
    """
    Recursively find all node_modules folders in the given root path.
    
    Args:
        root_path: The root directory to start searching from
        
    Returns:
        A list of paths to node_modules folders
    """
    node_modules_paths = []
    
    try:
        for dirpath, dirnames, _ in os.walk(root_path):
            # Check if node_modules is in the current directory
            if 'node_modules' in dirnames:
                node_modules_path = os.path.join(dirpath, 'node_modules')
                node_modules_paths.append(node_modules_path)
                # Remove node_modules from dirnames to avoid traversing into it
                dirnames.remove('node_modules')
    except PermissionError as e:
        print(f"⚠️  Permissão negada ao acessar: {e}")
    except Exception as e:
        print(f"⚠️  Erro ao buscar pastas: {e}")
    
    return node_modules_paths


def get_folder_size(folder_path: str) -> float:
    """
    Calculate the total size of a folder in MB.
    
    Args:
        folder_path: Path to the folder
        
    Returns:
        Size in megabytes
    """
    total_size = 0
    try:
        for dirpath, _, filenames in os.walk(folder_path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                except (OSError, FileNotFoundError):
                    continue
    except Exception:
        pass
    
    return total_size / (1024 * 1024)  # Convert to MB


def delete_node_modules(paths: list[str]) -> tuple[int, int]:
    """
    Delete all node_modules folders from the given paths.
    
    Args:
        paths: List of node_modules folder paths to delete
        
    Returns:
        Tuple of (successful_deletions, failed_deletions)
    """
    success_count = 0
    failed_count = 0
    
    for path in paths:
        try:
            print(f"🗑️  Deletando: {path}")
            shutil.rmtree(path)
            success_count += 1
            print(f"✅ Deletado com sucesso!")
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
    
    # Ask for the folder path
    folder_path = input("📁 Digite o caminho da pasta para buscar node_modules: ").strip()
    
    # Remove quotes if user pasted a path with quotes
    folder_path = folder_path.strip('"').strip("'")
    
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
    node_modules_paths = find_node_modules(folder_path)
    
    if not node_modules_paths:
        print("✨ Nenhuma pasta node_modules encontrada!")
        return
    
    # Display found folders
    print(f"📦 Encontradas {len(node_modules_paths)} pasta(s) node_modules:\n")
    total_size = 0
    
    for i, path in enumerate(node_modules_paths, 1):
        size = get_folder_size(path)
        total_size += size
        print(f"{i}. {path}")
        print(f"   Tamanho: {size:.2f} MB")
    
    print(f"\n💾 Tamanho total: {total_size:.2f} MB ({total_size/1024:.2f} GB)")
    print()
    
    # Ask for confirmation
    confirmation = input("⚠️  Deseja realmente deletar todas essas pastas? (s/n): ").strip().lower()
    
    if confirmation not in ['s', 'sim', 'y', 'yes']:
        print("❌ Operação cancelada pelo usuário.")
        return
    
    print("\n🚀 Iniciando deleção...\n")
    
    # Delete the folders
    success, failed = delete_node_modules(node_modules_paths)
    
    # Summary
    print()
    print("=" * 60)
    print("📊 Resumo:")
    print(f"✅ Deletadas com sucesso: {success}")
    print(f"❌ Falhas: {failed}")
    print(f"💾 Espaço liberado: ~{total_size:.2f} MB ({total_size/1024:.2f} GB)")
    print("=" * 60)


if __name__ == "__main__":
    main()
