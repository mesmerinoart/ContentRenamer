# contentrenamer_toolbar.py
import unreal

ASSET_PATH = "/Game/ContentRenamer/ContentRenamer.ContentRenamer"
MENU_OWNER = "ContentRenamerTools"
ENTRY_NAME = "ContentRenamerButton"

# we'll try these menus in order; first one that exists will be used
CANDIDATE_MENUS = [
    "LevelEditor.LevelEditorToolBar.AssetsToolBar",
    "LevelEditor.LevelEditorToolBar",
    "ContentBrowser.ToolBar",   # fallback to Content Browser toolbar
]

@unreal.uclass()
class ContentRenamerEntry(unreal.ToolMenuEntryScript):
    @unreal.ufunction(override=True)
    def execute(self, context):
        if not unreal.EditorAssetLibrary.does_asset_exist(ASSET_PATH):
            unreal.log_error(f"[ContentRenamer] EUW not found: {ASSET_PATH}")
            return
        euw = unreal.EditorAssetLibrary.load_asset(ASSET_PATH)
        sus = unreal.get_editor_subsystem(unreal.EditorUtilitySubsystem)
        sus.spawn_and_register_tab(euw)

    def init_as_toolbar_button(self, menu_name: str):
        self.data.menu = menu_name
        self.data.advanced.entry_type = unreal.MultiBlockType.TOOL_BAR_BUTTON
        self.data.icon = unreal.ScriptSlateIcon("EditorStyle", "InputBindingEditor.AssetEditor")
# fallback: unreal.ScriptSlateIcon("EditorStyle", "GenericCommands.Rename")
# fallback: unreal.ScriptSlateIcon("EditorStyle", "Icons.Edit")

def Run():
    menus = unreal.ToolMenus.get()

    # choose first available menu
    chosen = None
    for m in CANDIDATE_MENUS:
        if menus.find_menu(m) is not None:
            chosen = m
            break
    if not chosen:
        unreal.log_error("[ContentRenamer] No suitable toolbar menu found.")
        return

    # create and add the entry (label/tooltip are set via init_entry)
    entry = ContentRenamerEntry()
    entry.init_as_toolbar_button(chosen)
    entry.init_entry(MENU_OWNER, ENTRY_NAME, "ContentRenamer", "Open ContentRenamer")

    menus.extend_menu(chosen).add_menu_entry_object(entry)
    menus.refresh_all_widgets()
    unreal.log(f"[ContentRenamer] Toolbar button registered on {chosen}")

# auto-run when used as a Startup Script
Run()
