/**
 * GDevelop - Cooldown Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */

#include "CooldownBehavior.h"
#include "GDCore/Extensions/PlatformExtension.h"
#include "GDCore/Project/BehaviorsSharedData.h"
#include "GDCore/Tools/Localization.h"

void DeclareCooldownBehaviorExtension(gd::PlatformExtension& extension) {
  extension
      .SetExtensionInformation("CooldownBehavior",
                               _("Cooldown"),
                               _("Adds a cooldown to an object."),
                               "Jules",
                               "Open source (MIT License)")
      .SetCategory("Game mechanic")
      .SetTags("cooldown, timer, turn")
      .SetExtensionHelpPath("/behaviors/cooldown");

  gd::BehaviorMetadata& aut = extension.AddBehavior(
      "CooldownBehavior",
      _("Cooldown"),
      "Cooldown",
      _("Adds a cooldown to an object."),
      "",
      "CppPlatform/Extensions/CooldownIcon.png",
      "CooldownBehavior",
      std::make_shared<CooldownBehavior>(),
      std::make_shared<gd::BehaviorsSharedData>());

  aut.AddAction("StartCooldown",
                _("Start the cooldown"),
                _("Start or restart the cooldown of the object."),
                _("Start the cooldown for _PARAM0_"),
                "",
                "res/actions/timer24.png",
                "res/actions/timer.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "CooldownBehavior")
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("startCooldown")
      .SetIncludeFile("Extensions/CooldownBehavior/cooldownruntimebehavior.js");

  aut.AddAction("StopCooldown",
                _("Stop the cooldown"),
                _("Stop the cooldown of the object."),
                _("Stop the cooldown for _PARAM0_"),
                "",
                "res/actions/timer24.png",
                "res/actions/timer.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "CooldownBehavior")
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("stopCooldown")
      .SetIncludeFile("Extensions/CooldownBehavior/cooldownruntimebehavior.js");

  aut.AddCondition("IsCooldownActive",
                   _("Cooldown is active"),
                   _("Check if the cooldown of the object is active."),
                   _("The cooldown for _PARAM0_ is active"),
                   "",
                   "res/conditions/timer24.png",
                   "res/conditions/timer.png")
      .AddParameter("object", _("Object"))
      .AddParameter("behavior", _("Behavior"), "CooldownBehavior")
      .AddCodeOnlyParameter("currentScene", "")
      .SetFunctionName("isCooldownActive")
      .SetIncludeFile("Extensions/CooldownBehavior/cooldownruntimebehavior.js");
}
