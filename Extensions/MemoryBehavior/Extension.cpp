/**
 * GDevelop - Memory Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */

#include "MemoryBehavior.h"
#include "GDCore/Extensions/PlatformExtension.h"
#include "GDCore/Project/BehaviorsSharedData.h"
#include "GDCore/Tools/Localization.h"

void DeclareMemoryBehaviorExtension(gd::PlatformExtension& extension) {
  extension
      .SetExtensionInformation("MemoryBehavior",
                               _("Memory"),
                               _("Adds a memory to an object."),
                               "Jules",
                               "Open source (MIT License)")
      .SetCategory("Artificial Intelligence")
      .SetTags("memory, ai, npc")
      .SetExtensionHelpPath("/behaviors/memory");

  gd::BehaviorMetadata& aut = extension.AddBehavior(
      "MemoryBehavior",
      _("Memory"),
      "Memory",
      _("Adds a memory to an object."),
      "",
      "CppPlatform/Extensions/MemoryIcon.png",
      "MemoryBehavior",
      std::make_shared<MemoryBehavior>(),
      std::make_shared<gd::BehaviorsSharedData>());

  aut.AddAction("AddMemory",
                _("Add a memory"),
                _("Add a memory to the object."),
                _("Add memory _PARAM2_ with value _PARAM3_ to _PARAM0_"),
                "",
                "res/actions/memory24.png",
                "res/actions/memory.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "MemoryBehavior")
      .AddParameter("string", _("Memory name"))
      .AddParameter("expression", _("Memory value"))
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("addMemory")
      .SetIncludeFile("Extensions/MemoryBehavior/memoryruntimebehavior.js");

  aut.AddAction("RemoveMemory",
                _("Remove a memory"),
                _("Remove a memory from the object."),
                _("Remove memory _PARAM2_ from _PARAM0_"),
                "",
                "res/actions/memory24.png",
                "res/actions/memory.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "MemoryBehavior")
      .AddParameter("string", _("Memory name"))
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("removeMemory")
      .SetIncludeFile("Extensions/MemoryBehavior/memoryruntimebehavior.js");

  aut.AddCondition("HasMemory",
                   _("Has a memory"),
                   _("Check if the object has a memory."),
                   _("_PARAM0_ has memory _PARAM2_"),
                   "",
                   "res/conditions/memory24.png",
                   "res/conditions/memory.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "MemoryBehavior")
      .AddParameter("string", _("Memory name"))
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("hasMemory")
      .SetIncludeFile("Extensions/MemoryBehavior/memoryruntimebehavior.js");

  aut.AddExpression("GetMemory",
                    _("Get a memory"),
                    _("Get a memory from the object."),
                    _("_PARAM0_ has memory _PARAM2_"),
                    "",
                    "res/expressions/memory24.png",
                    "res/expressions/memory.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "MemoryBehavior")
      .AddParameter("string", _("Memory name"))
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("getMemory")
      .SetIncludeFile("Extensions/MemoryBehavior/memoryruntimebehavior.js");
}
