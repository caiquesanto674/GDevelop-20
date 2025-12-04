/**
 * GDevelop - Cooldown Behavior Extension
 * Copyright (c) 2023 Jules
 * This project is released under the MIT License.
 */
#include "CooldownBehavior.h"

#include <map>

#include "GDCore/CommonTools.h"
#include "GDCore/Project/PropertyDescriptor.h"
#include "GDCore/Serialization/SerializerElement.h"
#include "GDCore/Tools/Localization.h"

void CooldownBehavior::InitializeContent(gd::SerializerElement& content) {
  content.SetAttribute("duration", 1.0);
  content.SetAttribute("turnBased", false);
}

std::map<gd::String, gd::PropertyDescriptor> CooldownBehavior::GetProperties(
    const gd::SerializerElement& behaviorContent) const {
  std::map<gd::String, gd::PropertyDescriptor> properties;

  properties[_("Duration")]
      .SetValue(gd::String::From(behaviorContent.GetDoubleAttribute("duration")))
      .SetType("Number")
      .SetLabel(_("Cooldown duration (in seconds or turns)"));

  properties[_("Turn-based")]
      .SetValue(behaviorContent.GetBoolAttribute("turnBased") ? "true" : "false")
      .SetType("Boolean")
      .SetLabel(_("Turn-based cooldown"));

  return properties;
}

bool CooldownBehavior::UpdateProperty(gd::SerializerElement& behaviorContent,
                                      const gd::String& name,
                                      const gd::String& value) {
  if (name == "Duration")
    behaviorContent.SetAttribute("duration", value.To<double>());
  else if (name == "Turn-based")
    behaviorContent.SetAttribute("turnBased", value == "1");
  else
    return false;

  return true;
}
