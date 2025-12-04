/**
 * GDevelop - Cooldown Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */
#if defined(GD_IDE_ONLY)
#include "GDCore/Extensions/PlatformExtension.h"
#include "GDCore/Tools/Localization.h"

#include <iostream>

void DeclareCooldownBehaviorExtension(gd::PlatformExtension& extension);

/**
 * \brief This class declares information about the JS extension.
 */
class CooldownBehaviorJsExtension : public gd::PlatformExtension {
 public:
  /**
   * \brief Constructor of an extension declares everything the extension
   * contains: objects, actions, conditions and expressions.
   */
  CooldownBehaviorJsExtension() {
    DeclareCooldownBehaviorExtension(*this);

    GetBehaviorMetadata("CooldownBehavior::CooldownBehavior")
        .SetIncludeFile("Extensions/CooldownBehavior/cooldownruntimebehavior.js");
    GD_COMPLETE_EXTENSION_COMPILATION_INFORMATION();
  };
};

#if defined(EMSCRIPTEN)
extern "C" gd::PlatformExtension* CreateGDJSCooldownBehaviorExtension() {
  return new CooldownBehaviorJsExtension;
}
#else
/**
 * Used by GDevelop to create the extension class
 * -- Do not need to be modified. --
 */
extern "C" gd::PlatformExtension* GD_EXTENSION_API CreateGDJSExtension() {
  return new CooldownBehaviorJsExtension;
}
#endif
#endif
